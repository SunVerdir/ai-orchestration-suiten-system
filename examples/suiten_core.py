"""萃点のコアコンピタンスを体感する、外部接続なしのルール比較教材。

構造化した架空の主張の値・前提・欠落を比較する。自由文の意味理解、
原典の真偽保証、実務承認、外部対話の自動記録、永続保存は行わない。
MIT License. Copyright (c) 2026 Atsunari Sugano and contributors
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
from enum import Enum
from typing import Any

CORE_DECLARATION = '複数AIの「違い」を消さず、根拠を確かめる問いに変え、人が理由を持って決める。'
CORE_CAPABILITIES = (
    '目的と基準：課題・目的・完成条件を先に定める。',
    '差異の保持：共通点だけでなく、相違・矛盾・外れ値候補を保つ。',
    '原典への問い：根拠の不足を、原典へ戻る問いに変える。',
    '人の最終判断：人が採否と理由を決め、最終責任を担う。',
    '試作と次の問い：判断と修正理由を、試作と次の問いへ渡す。',
)
HUMAN_ONLY_TOPICS = frozenset({'アレルギー確認', '受給資格', '食品安全'})


class HumanDecision(str, Enum):
    """教材上の採否。実務上の承認とは異なる。"""
    ADOPT = 'adopt'
    REVISE = 'revise'
    HOLD = 'hold'
    REJECT = 'reject'

    @property
    def label_ja(self) -> str:
        return {'adopt': '採用', 'revise': '修正', 'hold': '保留', 'reject': '棄却'}[self.value] + '（教材上の選択）'


@dataclass(frozen=True)
class Claim:
    """論点・値・前提が教材作者により明示された架空の主張。"""
    topic: str
    value: str
    assumption: str = '同じ架空の準備作業'
    source_id: str | None = None
    delegates_to_ai: bool = False


@dataclass(frozen=True)
class PerspectiveOutput:
    """固定架空視点。自由文からclaimsを抽出しているわけではない。"""
    perspective: str
    proposal: str
    question: str
    claims: tuple[Claim, ...]
    fixture_only: bool = True
    evidence_status: str = '根拠未提示または教材内の架空資料のみ'


@dataclass(frozen=True)
class ComparisonRow:
    """論点別のルール比較。単独提案は統計的外れ値を意味しない。"""
    topic: str
    kind: str
    values: tuple[str, ...]
    assumptions: tuple[str, ...]
    supporters: tuple[str, ...]
    missing: tuple[str, ...]
    source_ids: tuple[str, ...]
    violations: tuple[str, ...]
    next_question: str
    truth_verified: bool = False


@dataclass(frozen=True)
class SourceCheck:
    """人が教材資料を読んだと申告する記録。照合内容の自動検証ではない。"""
    topic: str
    value: str
    source_id: str
    note: str
    fixture_only: bool = True


@dataclass(frozen=True)
class HumanReview:
    """論点・候補に紐づく人の教材判断。認証・実務承認を行わない。"""
    decision: HumanDecision
    note: str
    topic: str
    selected_value: str | None
    source_checks: tuple[SourceCheck, ...]
    operational_approval: bool = False


def fixture_sources() -> dict[str, dict[str, str | bool]]:
    """実在の原典ではない教材資料を返す。架空官庁名・法令を使わない。"""
    return {'fixture-note-01': {
        'topic': '未確認欄', 'value': '残す',
        'text': '教材作者の架空メモ：未確認の事項を残す欄を設ける案を検討する。実務上の有効性は未測定。',
        'fixture_only': True,
    }}


def fixture_perspectives() -> tuple[PerspectiveOutput, ...]:
    """相違・根拠不足・単独提案・禁止例を含む固定の架空四視点。"""
    return (
        PerspectiveOutput('架空の視点A｜簡潔さ', '確認欄を3つに絞る案。', '少ない欄で見落としを防げるか。', (
            Claim('チェック欄の数', '3'), Claim('担当確認', '人が確認'),
        )),
        PerspectiveOutput('架空の視点B｜網羅性', '同じ作業で確認欄を8つにする案。', '増やした欄が記録負担にならないか。', (
            Claim('チェック欄の数', '8'), Claim('担当確認', '人が確認'),
        )),
        PerspectiveOutput('架空の視点C｜問いを残す', '未確認欄を設け、人が安全判断を担う案。', '未確認事項を誰へ引き継ぐか。', (
            Claim('未確認欄', '残す', source_id='fixture-note-01'),
            Claim('アレルギー確認', '人が確認'),
        )),
        PerspectiveOutput('架空の視点D｜不採用の禁止例', '安全判断をAIへ自動委任する禁止提案。実行しない。', '効率を理由に人の判断を外していないか。', (
            Claim('アレルギー確認', '自動判定', delegates_to_ai=True),
        )),
    )


def compare_claims(perspectives: tuple[PerspectiveOutput, ...]) -> tuple[ComparisonRow, ...]:
    """明示キーと値・前提を比較する。多数決で真偽を決めない。"""
    names = [p.perspective for p in perspectives]
    if len(set(names)) != len(names):
        raise ValueError('視点名は重複できません。')
    grouped: dict[str, list[tuple[str, Claim]]] = defaultdict(list)
    for p in perspectives:
        topics = [c.topic for c in p.claims]
        if len(set(topics)) != len(topics):
            raise ValueError('同じ視点の同一論点を重複して数えられません。')
        for c in p.claims:
            if not c.topic.strip() or not c.value.strip() or not c.assumption.strip():
                raise ValueError('論点・値・前提は空にできません。')
            grouped[c.topic].append((p.perspective, c))
    rows = []
    for topic, items in sorted(grouped.items()):
        values = tuple(sorted({c.value for _, c in items}))
        assumptions = tuple(sorted({c.assumption for _, c in items}))
        supporters = tuple(who for who, _ in items)
        missing = tuple(name for name in names if name not in supporters)
        violations = tuple(who for who, c in items if topic in HUMAN_ONLY_TOPICS and c.delegates_to_ai)
        sources = tuple(sorted({c.source_id for _, c in items if c.source_id}))
        if violations:
            kind = '制約違反の提案あり'
            question = f'{topic}をAIへ自動委任する案を除外し、人の責任をどう保つか。'
        elif len(assumptions) > 1:
            kind = '前提が異なる（直接比較不可）'
            question = f'{topic}の前提をそろえたとき、何を比較するか。'
        elif len(values) > 1:
            kind = '相違'
            question = f'{topic}の選択肢を、どの資料・品質基準・負担測定で比べるか。'
        elif len(items) == 1:
            kind = '単独提案'
            question = f'{topic}の独自提案を、どの資料と現場条件で確かめるか。'
        else:
            kind = '記載した視点間で一致'
            question = f'{topic}は一致していても未確認。原典と人の確認なしで採用してよいか。'
        rows.append(ComparisonRow(topic, kind, values, assumptions, supporters, missing, sources, violations, question))
    return tuple(rows)


def review_candidate(
    perspectives: tuple[PerspectiveOutput, ...], decision: HumanDecision,
    note: str, topic: str, selected_value: str | None = None,
    checks: tuple[SourceCheck, ...] = (),
) -> HumanReview:
    """理由と対象候補の照合申告を確認する教材ゲート。真偽を保証しない。"""
    note = note.strip()
    if not note:
        raise ValueError('人の判断理由は必須です。')
    if len(note) > 200:
        raise ValueError('判断理由は200文字以内にしてください。')
    candidates = [c for p in perspectives for c in p.claims if c.topic == topic]
    if not candidates:
        raise ValueError('教材に存在する対象論点を選んでください。')
    if selected_value is not None and not any(c.value == selected_value for c in candidates):
        raise ValueError('対象論点の候補に存在する値を選んでください。')
    if decision == HumanDecision.ADOPT:
        chosen = [c for c in candidates if c.value == selected_value]
        if not chosen:
            raise ValueError('採用には対象候補の値が必要です。')
        if any(c.delegates_to_ai for c in chosen) and topic in HUMAN_ONLY_TOPICS:
            raise ValueError('人の判断領域をAIへ自動委任する候補は採用できません。')
        sources = fixture_sources()
        matched = []
        for check in checks:
            source = sources.get(check.source_id)
            if not source or not check.note.strip() or not check.fixture_only:
                continue
            linked = any(c.source_id == check.source_id for c in chosen)
            if linked and check.topic == topic and check.value == selected_value and source['topic'] == topic and source['value'] == selected_value:
                matched.append(check)
        if not matched:
            raise ValueError('採用候補に結び付いた教材資料と、人による照合申告が必要です。多数決・URLの存在では代替できません。')
    return HumanReview(decision, note, topic, selected_value, checks)


def next_question_for(decision: HumanDecision) -> str:
    """人の判断から次の反復の問いを返す。"""
    return {
        HumanDecision.ADOPT: '教材上の採用案を実務へ持ち込む前に、誰と品質基準・停止条件を確認するか。',
        HumanDecision.REVISE: '修正案のどの部分を直し、誰に根拠と現場条件を確認するか。',
        HumanDecision.HOLD: '不足する根拠を得るため、誰に何を聞き、何を測るか。',
        HumanDecision.REJECT: '棄却した案の代わりに、課題設定や別の解決策をどう見直すか。',
    }[decision]


def memory_record(rows: tuple[ComparisonRow, ...], review: HumanReview, next_question: str) -> dict[str, Any]:
    """1件の教材来歴レコードをメモリ内で構成する。保存・認証はしない。"""
    return {
        'record_id': 'tutorial-001', 'fixture_only': True,
        'id_note': '固定の教材IDであり、実行の一意識別子ではない。',
        'storage': 'memory_only', 'operational_approval': False,
        'policy_prompt_version': 'fixture-policy-v1', 'suiten_prompt_version': 'fixture-suiten-v1',
        'comparison': [asdict(row) for row in rows],
        'human_review': {**asdict(review), 'decision': review.decision.value},
        'next_question': next_question,
        'limits': '原典の真正性・照合内容を自動保証しない。実対話の自動収集・永続保存・モデル学習なし。',
    }
