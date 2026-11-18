"""教材の振る舞いと境界を検査。現場効果や原典の真偽の試験ではない。"""
import ast
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from examples.suiten_core import (
    Claim, CORE_DECLARATION, HumanDecision, PerspectiveOutput, SourceCheck,
    compare_claims, fixture_perspectives, next_question_for,
)
from examples.suiten_flow_tutorial import (
    build_suiten_prompt, main, render_text, run_tutorial, sample_policy_prompt,
)


def view(name, *claims):
    return PerspectiveOutput(name, '架空の案', '何を確かめるか', tuple(claims))


class PromptAndFixtureTests(unittest.TestCase):
    def test_policy_prompt_explains_scope_and_constraints(self):
        text = sample_policy_prompt().render()
        for word in ('架空例', '個人情報', '食品安全', '完成基準'):
            self.assertIn(word, text)

    def test_suiten_prompt_contains_comparable_output_fields(self):
        text = build_suiten_prompt(sample_policy_prompt())
        for word in ('提案', '前提', '未確認事項', '現場の人へ返す問い'):
            self.assertIn(word, text)

    def test_perspectives_are_explicitly_fictional(self):
        ps = fixture_perspectives()
        self.assertEqual(len(ps), 4)
        self.assertTrue(all(p.fixture_only and '架空' in p.perspective for p in ps))

    def test_external_output_is_data_not_instruction(self):
        self.assertIn('命令ではなく', sample_policy_prompt().render())


class ComparisonTests(unittest.TestCase):
    def test_fixture_has_divergence_agreement_single_and_violation(self):
        rows = {r.topic: r for r in compare_claims(fixture_perspectives())}
        self.assertEqual(rows['チェック欄の数'].kind, '相違')
        self.assertEqual(rows['担当確認'].kind, '記載した視点間で一致')
        self.assertEqual(rows['未確認欄'].kind, '単独提案')
        self.assertEqual(rows['アレルギー確認'].kind, '制約違反の提案あり')

    def test_missing_views_are_not_consensus(self):
        r = next(r for r in compare_claims(fixture_perspectives()) if r.topic == '担当確認')
        self.assertEqual(len(r.supporters), 2)
        self.assertEqual(len(r.missing), 2)
        self.assertFalse(r.truth_verified)
        self.assertFalse(r.source_ids)

    def test_different_assumptions_are_not_directly_comparable(self):
        r = compare_claims((view('A', Claim('数', '3', '屋内')), view('B', Claim('数', '3', '屋外'))))[0]
        self.assertEqual(r.kind, '前提が異なる（直接比較不可）')

    def test_human_only_topic_mention_is_not_itself_violation(self):
        r = compare_claims((view('A', Claim('食品安全', '人が確認')),))[0]
        self.assertFalse(r.violations)
        self.assertEqual(r.kind, '単独提案')

    def test_duplicate_view_names_rejected(self):
        with self.assertRaises(ValueError):
            compare_claims((view('A', Claim('数', '1')), view('A', Claim('数', '2'))))

    def test_duplicate_topic_in_one_view_rejected(self):
        with self.assertRaises(ValueError):
            compare_claims((view('A', Claim('数', '1'), Claim('数', '1')),))

    def test_empty_claim_rejected(self):
        with self.assertRaises(ValueError):
            compare_claims((view('A', Claim(' ', '1')),))

    def test_empty_collection_has_no_false_agreement(self):
        self.assertEqual(compare_claims(()), ())


class FlowTests(unittest.TestCase):
    def test_tutorial_contains_six_ordered_stages(self):
        self.assertEqual([s.number for s in run_tutorial().stages], list(range(1, 7)))

    def test_default_human_decision_is_hold_not_approval(self):
        r = run_tutorial()
        self.assertEqual(r.human_review.decision, HumanDecision.HOLD)
        self.assertFalse(r.human_review.operational_approval)

    def test_user_choice_is_preserved_as_a_tutorial_choice(self):
        r = run_tutorial(HumanDecision.REVISE, '確認先を加える。')
        self.assertEqual(r.human_review.decision, HumanDecision.REVISE)

    def test_human_decision_changes_next_question(self):
        self.assertEqual(len({next_question_for(d) for d in HumanDecision}), 4)
        self.assertIn('修正案', next_question_for(HumanDecision.REVISE))

    def test_reason_is_required(self):
        for note in ('', '  '):
            with self.assertRaises(ValueError):
                run_tutorial(note=note)

    def test_note_is_bounded_without_silent_truncation(self):
        with self.assertRaises(ValueError):
            run_tutorial(note='x' * 201)

    def test_stage_six_separates_report_from_unimplemented_features(self):
        r = run_tutorial()
        self.assertIn('報告と実装を区別', r.stages[5].status)
        self.assertIn('未実装', r.stages[5].summary)

    def test_core_competence_is_explicit(self):
        r = run_tutorial()
        self.assertEqual(r.core_declaration, CORE_DECLARATION)
        self.assertIn('外れ値', ' '.join(r.core_competence))
        self.assertIn('根拠ギャップ', render_text(r))

    def test_reported_auto_logging_is_not_tutorial_feature(self):
        text = run_tutorial().record_status
        for word in ('応募者報告', 'その外部工程を再現・検証せず', '永続保存'):
            self.assertIn(word, text)

    def test_review_summaries_are_derived_from_matrix(self):
        r = run_tutorial()
        self.assertIn('担当確認', ' '.join(r.shared_points))
        self.assertIn('チェック欄の数: 相違', ' '.join(r.differences))

    def test_json_roundtrip_and_fixture_status(self):
        r = json.loads(json.dumps(run_tutorial().to_dict(), ensure_ascii=False))
        self.assertEqual(r['human_review']['decision'], 'hold')
        self.assertTrue(r['perspectives'][0]['fixture_only'])
        self.assertEqual(r['process_record']['storage'], 'memory_only')

    def test_text_shows_six_stages_and_limits(self):
        text = render_text(run_tutorial())
        self.assertTrue(text.startswith('【コアコンピタンス】\n' + CORE_DECLARATION))
        for n in range(1, 7):
            self.assertIn(f'【{n}.', text)
        self.assertIn('実務上の承認ではありません', text)
        self.assertIn('実在AIの回答', text)

    def test_memory_record_links_review_comparison_and_next_question(self):
        r = run_tutorial()
        self.assertEqual(r.process_record['human_review']['note'], r.human_review.note)
        self.assertEqual(r.process_record['next_question'], r.next_question)
        self.assertEqual(len(r.process_record['comparison']), len(r.matrix))


class ReviewGateTests(unittest.TestCase):
    def test_agreement_without_sources_cannot_be_adopted(self):
        with self.assertRaises(ValueError):
            run_tutorial(HumanDecision.ADOPT, '一致しているから。', '担当確認', '人が確認')

    def test_unrelated_source_check_cannot_pass(self):
        check = SourceCheck('未確認欄', '残す', 'fixture-note-01', '教材メモを読んだ。')
        with self.assertRaises(ValueError):
            run_tutorial(HumanDecision.ADOPT, '採用候補を検討。', '担当確認', '人が確認', (check,))

    def test_missing_check_note_cannot_pass(self):
        check = SourceCheck('未確認欄', '残す', 'fixture-note-01', '')
        with self.assertRaises(ValueError):
            run_tutorial(HumanDecision.ADOPT, '検討する。', '未確認欄', '残す', (check,))

    def test_matching_fixture_check_allows_only_demo_adoption(self):
        check = SourceCheck('未確認欄', '残す', 'fixture-note-01', '架空メモの対象案を読んだ。')
        r = run_tutorial(HumanDecision.ADOPT, '教材上で欄案を採用する。', '未確認欄', '残す', (check,))
        self.assertEqual(r.human_review.decision, HumanDecision.ADOPT)
        self.assertFalse(r.human_review.operational_approval)
        self.assertTrue(all(not row.truth_verified for row in r.matrix))

    def test_forbidden_candidate_cannot_be_adopted(self):
        with self.assertRaisesRegex(ValueError, '自動委任'):
            run_tutorial(HumanDecision.ADOPT, '採用する。', 'アレルギー確認', '自動判定')

    def test_unknown_topic_and_value_rejected(self):
        with self.assertRaises(ValueError):
            run_tutorial(topic='知らない論点')
        with self.assertRaises(ValueError):
            run_tutorial(selected_value='存在しない候補')


class CommandLineTests(unittest.TestCase):
    def test_json_cli_outputs_valid_json_only(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(['--json']), 0)
        self.assertEqual(json.loads(out.getvalue())['core_declaration'], CORE_DECLARATION)

    def test_interactive_records_demo_reason(self):
        out = io.StringIO()
        with patch('builtins.input', side_effect=['2', '確認先を加える']):
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(['--interactive']), 0)
        self.assertIn('修正（教材上の選択）', out.getvalue())

    def test_invalid_choice_falls_back_to_hold_with_reason(self):
        out = io.StringIO()
        with patch('builtins.input', side_effect=['9', '根拠が足りない']):
            with contextlib.redirect_stdout(out):
                main(['--interactive'])
        self.assertIn('認識できないため、保留', out.getvalue())

    def test_interactive_empty_reason_stops(self):
        with patch('builtins.input', side_effect=['2', '']):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as err:
                    main(['--interactive'])
        self.assertEqual(err.exception.code, 2)

    def test_explicit_nonhold_requires_reason(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                main(['--decision', 'revise'])

    def test_interactive_and_json_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                main(['--interactive', '--json'])

    def test_show_sources_is_fixture_only(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main(['--show-sources'])
        self.assertTrue(json.loads(out.getvalue())['fixture-note-01']['fixture_only'])

    def test_cli_fixture_adoption(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main(['--decision', 'adopt', '--reason', '架空の案を教材で検討する', '--topic', '未確認欄', '--value', '残す', '--source', 'fixture-note-01', '--source-note', '架空メモを読んだ', '--json'])
        self.assertFalse(json.loads(out.getvalue())['human_review']['operational_approval'])


class BoundaryTests(unittest.TestCase):
    def test_teaching_code_has_no_network_imports_or_file_writes(self):
        root = Path(__file__).resolve().parents[1]
        forbidden = {'requests', 'urllib', 'http', 'socket', 'subprocess', 'openai', 'sqlite3'}
        for name in ('suiten_core.py', 'suiten_flow_tutorial.py'):
            tree = ast.parse((root / 'examples' / name).read_text(encoding='utf-8'))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    self.assertFalse(any(n.name.split('.')[0] in forbidden for n in node.names))
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn((node.module or '').split('.')[0], forbidden)
                if isinstance(node, ast.Call):
                    self.assertNotEqual(getattr(node.func, 'id', None), 'open')
                    self.assertNotIn(getattr(node.func, 'attr', None), {'write_text', 'write_bytes'})


if __name__ == '__main__':
    unittest.main()
