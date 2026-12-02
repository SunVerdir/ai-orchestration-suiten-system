"""子ども食堂DAO政策形成用のオフライン・スタブ。

このモジュールは、複数AIの候補を人が登録し、確認論点・出典・判断状態を
可視化するための説明用サンプルです。外部AI/API、実データベース、認証、
食品安全判定、実際の人員・食材・寄付の配分は実装していません。

実行例:
    python3 examples/kodomo_shokudo_dao_policy_stub.py

テスト:
    python3 -m unittest discover -s tests -p 'test_policy_stub.py'

MIT License. Copyright (c) 2026 Atsunari Sugano and contributors
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
from typing import Mapping, Sequence


class ReviewKind(str, Enum):
    """人が確認する論点の種類。いずれも自動で正誤を判定しない。"""

    SOURCE_MISSING_OR_UNKNOWN = "source_missing_or_unknown"
    STRUCTURED_VALUE_DIFFERENCE = "structured_value_difference"
    TEXT_REQUIRES_MANUAL_COMPARISON = "text_requires_manual_comparison"
    STRUCTURED_VALUES_ALIGN_UNVERIFIED = "structured_values_align_but_unverified"


class DecisionAction(str, Enum):
    """人が記録する判断。AI出力から自動設定しない。"""

    ADOPT = "adopt"
    REVISE = "revise"
    HOLD = "hold"
    REJECT = "reject"


@dataclass(frozen=True)
class EvidencePack:
    """確認対象となる出典IDと説明の一覧。原資料そのものは保持しない。"""

    sources: Mapping[str, str]

    def contains(self, source_id: str | None) -> bool:
        return bool(source_id) and source_id in self.sources


@dataclass(frozen=True)
class AICandidate:
    """人が手作業で登録するAI候補。モデル呼び出しや出典検証は行わない。"""

    candidate_id: str
    model_label: str
    claim_id: str
    statement: str
    source_id: str | None = None
    structured_value: str | None = None
    unit: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("candidate_id", "model_label", "claim_id", "statement"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must not be blank")
        if (self.structured_value is None) != (self.unit is None):
            raise ValueError("structured_value and unit must be supplied together")
        if self.source_id is not None and not self.source_id.strip():
            raise ValueError("source_id must be None or a non-blank identifier")


@dataclass(frozen=True)
class SuitenIssue:
    """候補から機械的に作る確認カード。すべて人の確認を要する。"""

    issue_id: str
    claim_id: str
    kind: ReviewKind
    candidate_ids: tuple[str, ...]
    source_ids: tuple[str, ...]
    source_problems: tuple[str, ...]
    structured_values: tuple[tuple[str, str], ...]
    requires_human_review: bool = True


class SuitenReview:
    """候補を整理して確認論点を提示する簡易ルール。

    本クラスは文章の意味、事実の真偽、論理矛盾、AI間の合意を解析しません。
    構造化値の文字列差を提示するだけであり、同じ値であっても正しさを
    示しません。候補の採否は別途、人が一次資料を確認して判断します。
    """

    @staticmethod
    def extract(
        candidates: Sequence[AICandidate], evidence_pack: EvidencePack
    ) -> list[SuitenIssue]:
        if not candidates:
            return []
        ids = [candidate.candidate_id for candidate in candidates]
        if len(ids) != len(set(ids)):
            raise ValueError("candidate_id values must be unique")

        grouped: dict[str, list[AICandidate]] = {}
        for candidate in candidates:
            grouped.setdefault(candidate.claim_id, []).append(candidate)

        issues: list[SuitenIssue] = []
        for claim_id in sorted(grouped):
            group = grouped[claim_id]
            source_problems: list[str] = []
            for candidate in group:
                if not candidate.source_id:
                    source_problems.append(f"{candidate.candidate_id}: missing source")
                elif not evidence_pack.contains(candidate.source_id):
                    source_problems.append(
                        f"{candidate.candidate_id}: source not registered"
                    )

            values = sorted(
                {
                    (candidate.structured_value, candidate.unit)
                    for candidate in group
                    if candidate.structured_value is not None
                    and candidate.unit is not None
                }
            )
            complete_structured_values = all(
                candidate.structured_value is not None and candidate.unit is not None
                for candidate in group
            )
            if source_problems:
                kind = ReviewKind.SOURCE_MISSING_OR_UNKNOWN
            elif len(values) > 1:
                kind = ReviewKind.STRUCTURED_VALUE_DIFFERENCE
            elif len(group) > 1 and complete_structured_values and values:
                kind = ReviewKind.STRUCTURED_VALUES_ALIGN_UNVERIFIED
            else:
                kind = ReviewKind.TEXT_REQUIRES_MANUAL_COMPARISON

            issues.append(
                SuitenIssue(
                    issue_id=f"{claim_id}:{kind.value}",
                    claim_id=claim_id,
                    kind=kind,
                    candidate_ids=tuple(candidate.candidate_id for candidate in group),
                    source_ids=tuple(
                        sorted(
                            {
                                candidate.source_id
                                for candidate in group
                                if candidate.source_id
                                and evidence_pack.contains(candidate.source_id)
                            }
                        )
                    ),
                    source_problems=tuple(source_problems),
                    structured_values=tuple(values),
                )
            )
        return issues


@dataclass(frozen=True)
class AuditEvent:
    """一つの判断記録。ハッシュは連続性確認の補助で、認証ではない。"""

    sequence: int
    occurred_at_utc: str
    subject_id: str
    action: str
    reviewer_ref: str
    reason: str
    checked_source_id: str | None
    previous_hash: str
    event_hash: str


class InMemoryAuditLedger:
    """プロセス内だけに残る簡易イベント列。永続・改ざん耐性は提供しない。"""

    def __init__(self) -> None:
        self._events: list[AuditEvent] = []

    @property
    def events(self) -> tuple[AuditEvent, ...]:
        return tuple(self._events)

    @staticmethod
    def _digest(payload: Mapping[str, object]) -> str:
        encoded = json.dumps(
            payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def append(
        self,
        *,
        subject_id: str,
        action: DecisionAction,
        reviewer_ref: str,
        reason: str,
        checked_source_id: str | None,
    ) -> AuditEvent:
        if not subject_id.strip() or not reviewer_ref.strip() or not reason.strip():
            raise ValueError("subject_id, reviewer_ref and reason are required")
        if reviewer_ref.strip().lower() in {"ai", "system", "model"}:
            raise ValueError("reviewer_ref must identify a human role or pseudonym")

        previous_hash = self._events[-1].event_hash if self._events else "GENESIS"
        sequence = len(self._events) + 1
        occurred_at = datetime.now(timezone.utc).isoformat()
        payload: dict[str, object] = {
            "sequence": sequence,
            "occurred_at_utc": occurred_at,
            "subject_id": subject_id,
            "action": action.value,
            "reviewer_ref": reviewer_ref,
            "reason": reason.strip(),
            "checked_source_id": checked_source_id,
            "previous_hash": previous_hash,
        }
        event = AuditEvent(**payload, event_hash=self._digest(payload))  # type: ignore[arg-type]
        self._events.append(event)
        return event

    def verify_chain(self) -> bool:
        """現在メモリ上にある順序の連続性を検査する。真正性は検証しない。"""
        previous_hash = "GENESIS"
        for expected_sequence, event in enumerate(self._events, start=1):
            payload = {
                "sequence": event.sequence,
                "occurred_at_utc": event.occurred_at_utc,
                "subject_id": event.subject_id,
                "action": event.action,
                "reviewer_ref": event.reviewer_ref,
                "reason": event.reason,
                "checked_source_id": event.checked_source_id,
                "previous_hash": event.previous_hash,
            }
            if event.sequence != expected_sequence or event.previous_hash != previous_hash:
                return False
            if self._digest(payload) != event.event_hash:
                return False
            previous_hash = event.event_hash
        return True


class HumanDecisionGate:
    """出典確認状況と人の判断理由を記録するゲート。認証機能ではない。"""

    def __init__(self, evidence_pack: EvidencePack, ledger: InMemoryAuditLedger) -> None:
        self.evidence_pack = evidence_pack
        self.ledger = ledger

    def decide(
        self,
        issue: SuitenIssue,
        *,
        action: DecisionAction,
        reviewer_ref: str,
        reason: str,
        selected_candidate_id: str | None = None,
        checked_source_id: str | None = None,
    ) -> AuditEvent:
        if not issue.requires_human_review:
            raise ValueError("all issues must remain subject to human review")
        if action == DecisionAction.ADOPT:
            if selected_candidate_id not in issue.candidate_ids:
                raise ValueError("adopting a candidate requires a listed candidate_id")
        if action in {DecisionAction.ADOPT, DecisionAction.REVISE}:
            if not self.evidence_pack.contains(checked_source_id):
                raise ValueError("adopt/revise requires a registered source to be checked")
            if checked_source_id not in issue.source_ids:
                raise ValueError("checked_source_id must be linked to this review issue")
        return self.ledger.append(
            subject_id=issue.issue_id,
            action=action,
            reviewer_ref=reviewer_ref,
            reason=reason,
            checked_source_id=checked_source_id,
        )


@dataclass(frozen=True)
class SupportRecord:
    """個人・世帯・受益者の情報を持たない事務イベントの最小形。"""

    record_id: str
    record_type: str
    source_ids: tuple[str, ...]
    review_state: str = "pending"


class SupportRecordStore:
    """メモリ上のデモ用記録箱。DB、暗号化、権限管理、PII検査はない。"""

    def __init__(self) -> None:
        self._records: dict[str, SupportRecord] = {}

    def add(self, record: SupportRecord) -> None:
        if not record.record_id.strip() or not record.record_type.strip():
            raise ValueError("record_id and record_type are required")
        if record.record_id in self._records:
            raise ValueError("record_id must be unique")
        if not record.source_ids or any(not source_id.strip() for source_id in record.source_ids):
            raise ValueError("at least one non-blank source_id is required")
        self._records[record.record_id] = record

    def list_records(self) -> tuple[SupportRecord, ...]:
        return tuple(self._records[key] for key in sorted(self._records))


@dataclass(frozen=True)
class WorkerSlot:
    """架空の役割枠。実在する個人の氏名・連絡先を入れない。"""

    slot_id: str
    skills: frozenset[str]
    available_minutes: int

    def __post_init__(self) -> None:
        if not self.slot_id.strip() or self.available_minutes < 0:
            raise ValueError("slot_id must be set and available_minutes non-negative")


@dataclass(frozen=True)
class WorkTask:
    """低リスク事務タスクの例。高リスク業務の適格性判定には使わない。"""

    task_id: str
    required_skills: frozenset[str]
    estimated_minutes: int
    priority: int

    def __post_init__(self) -> None:
        if not self.task_id.strip() or self.estimated_minutes < 0:
            raise ValueError("task_id must be set and estimated_minutes non-negative")


@dataclass(frozen=True)
class TaskPlan:
    """未承認の候補割当と未割当タスク。"""

    assignments: tuple[tuple[str, str], ...]
    unassigned_task_ids: tuple[str, ...]
    status: str = "proposal_pending_human_review"


class TaskAllocator:
    """技能ラベルと時間枠だけを見る、説明可能な貪欲法の候補生成器。

    最適化・公平性・資格・勤務規則・本人希望を保証せず、結果を自動確定しない。
    """

    @staticmethod
    def propose(tasks: Sequence[WorkTask], slots: Sequence[WorkerSlot]) -> TaskPlan:
        if len({task.task_id for task in tasks}) != len(tasks):
            raise ValueError("task_id values must be unique")
        if len({slot.slot_id for slot in slots}) != len(slots):
            raise ValueError("slot_id values must be unique")

        remaining = {slot.slot_id: slot.available_minutes for slot in slots}
        slot_by_id = {slot.slot_id: slot for slot in slots}
        assignments: list[tuple[str, str]] = []
        unassigned: list[str] = []

        ordered_tasks = sorted(tasks, key=lambda task: (-task.priority, task.task_id))
        for task in ordered_tasks:
            eligible = [
                slot
                for slot in slots
                if task.required_skills.issubset(slot.skills)
                and remaining[slot.slot_id] >= task.estimated_minutes
            ]
            if not eligible:
                unassigned.append(task.task_id)
                continue
            chosen = sorted(
                eligible,
                key=lambda slot: (-remaining[slot.slot_id], slot.slot_id),
            )[0]
            assignments.append((task.task_id, chosen.slot_id))
            remaining[chosen.slot_id] -= task.estimated_minutes

        return TaskPlan(tuple(assignments), tuple(unassigned))


@dataclass(frozen=True)
class ResourceNeed:
    """架空の組織枠が申告する希望量と受入上限（単位はグラム）。"""

    organization_slot_id: str
    requested_g: int
    capacity_g: int

    def __post_init__(self) -> None:
        if not self.organization_slot_id.strip():
            raise ValueError("organization_slot_id is required")
        if self.requested_g < 0 or self.capacity_g < 0:
            raise ValueError("requested_g and capacity_g must be non-negative")


@dataclass(frozen=True)
class ResourcePlan:
    """按分した数量のシナリオ案。適合性・安全性を判断しない。"""

    allocations_g: tuple[tuple[str, int], ...]
    unallocated_g: int
    status: str = "proposal_pending_human_review"


class ResourceScenarioSimulator:
    """希望量と受入上限だけを使う比例配分の説明用シミュレーター。

    食品の種類、期限、温度、アレルゲン、衛生、輸送、公平性、受益者資格は
    扱いません。実物の寄付・食材を配分する判断には利用できません。
    """

    @staticmethod
    def propose(available_g: int, needs: Sequence[ResourceNeed]) -> ResourcePlan:
        if available_g < 0:
            raise ValueError("available_g must be non-negative")
        ids = [need.organization_slot_id for need in needs]
        if len(ids) != len(set(ids)):
            raise ValueError("organization_slot_id values must be unique")

        effective_needs = {
            need.organization_slot_id: min(need.requested_g, need.capacity_g)
            for need in needs
        }
        total_need = sum(effective_needs.values())
        target = min(available_g, total_need)
        if total_need == 0 or target == 0:
            return ResourcePlan(
                tuple((slot_id, 0) for slot_id in sorted(effective_needs)), available_g
            )

        allocations: dict[str, int] = {}
        remainders: list[tuple[int, str]] = []
        for slot_id, need_g in effective_needs.items():
            base, remainder = divmod(target * need_g, total_need)
            allocations[slot_id] = base
            remainders.append((remainder, slot_id))

        remaining_grams = target - sum(allocations.values())
        for _, slot_id in sorted(remainders, key=lambda pair: (-pair[0], pair[1])):
            if remaining_grams == 0:
                break
            if allocations[slot_id] < effective_needs[slot_id]:
                allocations[slot_id] += 1
                remaining_grams -= 1

        return ResourcePlan(
            allocations_g=tuple(sorted(allocations.items())),
            unallocated_g=available_g - sum(allocations.values()),
        )


def run_demo() -> dict[str, object]:
    """架空データで各コンポーネントの出力を確認する。"""
    evidence = EvidencePack(
        sources={
            "fixture:process-note-001": "架空の事務工程メモ（説明用）",
            "fixture:policy-brief-001": "架空の政策ブリーフ（説明用）",
        }
    )
    candidates = [
        AICandidate(
            candidate_id="candidate-a",
            model_label="Model-A (fixture)",
            claim_id="admin_draft_minutes",
            statement="下書き作成を支援できる可能性がある。",
            source_id="fixture:process-note-001",
            structured_value="45",
            unit="minutes-estimate",
        ),
        AICandidate(
            candidate_id="candidate-b",
            model_label="Model-B (fixture)",
            claim_id="admin_draft_minutes",
            statement="実際の所要時間は測定が必要である。",
            source_id="fixture:policy-brief-001",
            structured_value="60",
            unit="minutes-estimate",
        ),
    ]
    issues = SuitenReview.extract(candidates, evidence)
    ledger = InMemoryAuditLedger()
    gate = HumanDecisionGate(evidence, ledger)
    decision = gate.decide(
        issues[0],
        action=DecisionAction.HOLD,
        reviewer_ref="role:research-aew-demo",
        reason="数値は架空例であり、実測根拠がないため保留。",
    )

    task_plan = TaskAllocator.propose(
        tasks=[
            WorkTask("draft_outline", frozenset({"writing"}), 45, 2),
            WorkTask("check_public_sources", frozenset({"research"}), 30, 1),
        ],
        slots=[
            WorkerSlot("slot-a", frozenset({"writing", "research"}), 60),
            WorkerSlot("slot-b", frozenset({"writing"}), 30),
        ],
    )
    resource_plan = ResourceScenarioSimulator.propose(
        available_g=4000,
        needs=[
            ResourceNeed("organization-a", requested_g=2500, capacity_g=2000),
            ResourceNeed("organization-b", requested_g=3000, capacity_g=3000),
        ],
    )
    record_store = SupportRecordStore()
    record_store.add(
        SupportRecord(
            record_id="fixture-record-001",
            record_type="administrative_checklist_draft",
            source_ids=("fixture:process-note-001",),
        )
    )

    return {
        "issues": [
            {
                "claim_id": issue.claim_id,
                "kind": issue.kind.value,
                "structured_values": issue.structured_values,
                "requires_human_review": issue.requires_human_review,
            }
            for issue in issues
        ],
        "human_decision": {
            "action": decision.action,
            "reviewer_ref": decision.reviewer_ref,
            "recorded_in_demo_ledger": True,
            "ledger_chain_valid_in_memory": ledger.verify_chain(),
        },
        "task_plan": asdict(task_plan),
        "resource_plan": asdict(resource_plan),
        "support_records": [asdict(record) for record in record_store.list_records()],
        "notice": "All data are fictional; proposals are not approved operational decisions.",
    }


if __name__ == "__main__":
    print(json.dumps(run_demo(), ensure_ascii=False, indent=2))
