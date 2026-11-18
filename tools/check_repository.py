"""相対リンク・CSV/JSON・素材・公開除外を検査する標準ライブラリツール。

外部URLの到達性、素材の権利、資料の真偽、業務効果は検証しない。
MIT License. Copyright (c) 2026 Atsunari Sugano and contributors
"""
from pathlib import Path
from urllib.parse import unquote
import csv
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
EXCLUDE = {'.git', '__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache'}
CORE = '複数AIの「違い」を消さず、根拠を確かめる問いに変え、人が理由を持って決める。'


def check_repository() -> list[str]:
    errors = []
    paths = [p for p in ROOT.rglob('*') if p.is_file() and not any(x in EXCLUDE for x in p.relative_to(ROOT).parts)]
    for p in paths:
        rel = p.relative_to(ROOT)
        if p.suffix.lower() in {'.pptx', '.docx', '.pdf', '.xlsx'} or '制作用メモ' in p.name or p.name.startswith('.env'):
            errors.append(f'公開除外候補の混入: {rel}')
        if p.suffix in {'.md', '.py', '.csv', '.txt', '.json', '.yml', '.ps1', '.sh'}:
            text = p.read_text(encoding='utf-8-sig')
            if not text.endswith('\n'):
                errors.append(f'末尾改行なし: {rel}')
        if p.suffix == '.md':
            for link in LINK.findall(text):
                target = link.strip().split()[0].strip('<>')
                if target.startswith(('https://', 'http://', 'mailto:', '#')):
                    continue
                target = unquote(target.split('#', 1)[0].split('?', 1)[0])
                if target and not (p.parent / target).exists():
                    errors.append(f'リンク切れ: {rel} → {target}')
            if re.search(r'https://[^\s)]+(?:X-Amz-Signature|X-Amz-Expires|Signature=)', text, re.I):
                errors.append(f'期限付き署名URL: {rel}')
        elif p.suffix == '.csv':
            with p.open(encoding='utf-8-sig', newline='') as f:
                rows = list(csv.reader(f))
            if rows and any(len(row) != len(rows[0]) for row in rows):
                errors.append(f'CSV列数不一致: {rel}')
        elif p.suffix == '.json':
            try:
                json.loads(text)
            except ValueError as error:
                errors.append(f'JSON不正: {rel}: {error}')
    for name in ('README.md', 'VISION.md', 'docs/core-competence.md', 'examples/suiten_core.py'):
        if CORE not in (ROOT / name).read_text(encoding='utf-8'):
            errors.append(f'コア宣言が不一致: {name}')
    for index in (1, 2):
        asset = ROOT / f'assets/ai-orchestration-suiten-diagram-{index}.png'
        if not asset.exists() or asset.stat().st_size == 0:
            errors.append(f'図版の不足: {asset.name}')
    with (ROOT / 'evidence/claims.csv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            for ref in row.get('public_reference', '').split(';'):
                ref = ref.strip()
                if not ref or ref.startswith(('http://', 'https://')):
                    continue
                if not (ROOT / ref).exists() and not (ROOT / 'evidence' / ref).exists():
                    errors.append(f'主張索引参照切れ: {row["claim_id"]} → {ref}')
    return errors


if __name__ == '__main__':
    errors = check_repository()
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        raise SystemExit(1)
    print('相対リンク・CSV/JSON・図版・コア宣言・公開除外候補: OK')
    print('外部URL・権利・事実性・業務効果はこの検査の対象外です。')
