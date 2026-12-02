"""Tests for the offline policy stub; all records use fictional fixtures."""

import unittest

from examples.kodomo_shokudo_dao_policy_stub import (
    AICandidate,
    DecisionAction,
    EvidencePack,
    HumanDecisionGate,
    InMemoryAuditLedger,
    ResourceNeed,
    ResourceScenarioSimulator,
    ReviewKind,
    SuitenReview,
    SupportRecord,
    SupportRecordStore,
    TaskAllocator,
    WorkerSlot,
    WorkTask,
)


class SuitenReviewTests(unittest.TestCase):
    def setUp(self):
        self.evidence = EvidencePack(
            sources={"fixture:source-a": "Fictional source A", "fixture:source-b": "Fictional source B"}
        )

    def test_structured_value_difference_is_flagged_not_resolved(self):
        candidates = [
            AICandidate("a", "Model-A", "claim-1", "Statement A", "fixture:source-a", "45", "minutes"),
            AICandidate("b", "Model-B", "claim-1", "Statement B", "fixture:source-b", "60", "minutes"),
        ]
        issue = SuitenReview.extract(candidates, self.evidence)[0]
        self.assertEqual(issue.kind, ReviewKind.STRUCTURED_VALUE_DIFFERENCE)
        self.assertTrue(issue.requires_human_review)
        self.assertEqual(issue.structured_values, (("45", "minutes"), ("60", "minutes")))

    def test_missing_or_unknown_source_requires_review(self):
        candidate = AICandidate("a", "Model-A", "claim-1", "Statement A", "fixture:unknown")
        issue = SuitenReview.extract([candidate], self.evidence)[0]
        self.assertEqual(issue.kind, ReviewKind.SOURCE_MISSING_OR_UNKNOWN)
        self.assertTrue(issue.source_problems)

    def test_text_is_not_semantically_compared(self):
        candidates = [
            AICandidate("a", "Model-A", "claim-1", "Text A", "fixture:source-a"),
            AICandidate("b", "Model-B", "claim-1", "Text B", "fixture:source-b"),
        ]
        issue = SuitenReview.extract(candidates, self.evidence)[0]
        self.assertEqual(issue.kind, ReviewKind.TEXT_REQUIRES_MANUAL_COMPARISON)
        self.assertTrue(issue.requires_human_review)

    def test_partial_structured_values_are_not_called_aligned(self):
        candidates = [
            AICandidate("a", "Model-A", "claim-1", "Text A", "fixture:source-a", "45", "minutes"),
            AICandidate("b", "Model-B", "claim-1", "Text B", "fixture:source-b"),
        ]
        issue = SuitenReview.extract(candidates, self.evidence)[0]
        self.assertEqual(issue.kind, ReviewKind.TEXT_REQUIRES_MANUAL_COMPARISON)

    def test_duplicate_candidate_ids_are_rejected(self):
        candidates = [
            AICandidate("same", "Model-A", "claim-1", "Text A"),
            AICandidate("same", "Model-B", "claim-1", "Text B"),
        ]
        with self.assertRaises(ValueError):
            SuitenReview.extract(candidates, self.evidence)


class HumanDecisionTests(unittest.TestCase):
    def setUp(self):
        self.evidence = EvidencePack(
            sources={"fixture:source-a": "Fictional source A", "fixture:source-b": "Fictional source B"}
        )
        self.candidate = AICandidate(
            "candidate-a", "Model-A", "claim-1", "Draft statement", "fixture:source-a", "45", "minutes"
        )
        self.issue = SuitenReview.extract([self.candidate], self.evidence)[0]
        self.ledger = InMemoryAuditLedger()
        self.gate = HumanDecisionGate(self.evidence, self.ledger)

    def test_adopt_requires_a_registered_source_and_candidate(self):
        with self.assertRaises(ValueError):
            self.gate.decide(
                self.issue,
                action=DecisionAction.ADOPT,
                reviewer_ref="role:reviewer-1",
                reason="Checked the source.",
                selected_candidate_id="candidate-a",
                checked_source_id="fixture:unknown",
            )
        event = self.gate.decide(
            self.issue,
            action=DecisionAction.ADOPT,
            reviewer_ref="role:reviewer-1",
            reason="Checked the registered fictional source.",
            selected_candidate_id="candidate-a",
            checked_source_id="fixture:source-a",
        )
        self.assertEqual(event.action, "adopt")
        self.assertTrue(self.ledger.verify_chain())

    def test_adopt_cannot_use_a_registered_but_unlinked_source(self):
        with self.assertRaises(ValueError):
            self.gate.decide(
                self.issue,
                action=DecisionAction.ADOPT,
                reviewer_ref="role:reviewer-1",
                reason="This source is not linked to the issue.",
                selected_candidate_id="candidate-a",
                checked_source_id="fixture:source-b",
            )

    def test_hold_can_be_recorded_without_source_confirmation(self):
        event = self.gate.decide(
            self.issue,
            action=DecisionAction.HOLD,
            reviewer_ref="role:reviewer-1",
            reason="Insufficient evidence; defer the decision.",
        )
        self.assertEqual(event.action, "hold")
        self.assertTrue(self.ledger.verify_chain())

    def test_ai_cannot_be_recorded_as_human_reviewer(self):
        with self.assertRaises(ValueError):
            self.gate.decide(
                self.issue,
                action=DecisionAction.HOLD,
                reviewer_ref="AI",
                reason="Fixture.",
            )


class ScenarioTests(unittest.TestCase):
    def test_task_allocator_returns_unapproved_plan_and_unassigned_items(self):
        plan = TaskAllocator.propose(
            tasks=[
                WorkTask("draft", frozenset({"writing"}), 30, 2),
                WorkTask("research", frozenset({"research"}), 60, 1),
            ],
            slots=[WorkerSlot("slot-a", frozenset({"writing"}), 30)],
        )
        self.assertEqual(plan.status, "proposal_pending_human_review")
        self.assertEqual(plan.assignments, (("draft", "slot-a"),))
        self.assertEqual(plan.unassigned_task_ids, ("research",))

    def test_resource_scenario_respects_need_capacity_and_conservation(self):
        plan = ResourceScenarioSimulator.propose(
            available_g=5_000,
            needs=[
                ResourceNeed("org-a", requested_g=4_000, capacity_g=2_000),
                ResourceNeed("org-b", requested_g=4_000, capacity_g=4_000),
            ],
        )
        allocations = dict(plan.allocations_g)
        self.assertEqual(sum(allocations.values()) + plan.unallocated_g, 5_000)
        self.assertLessEqual(allocations["org-a"], 2_000)
        self.assertLessEqual(allocations["org-b"], 4_000)
        self.assertEqual(plan.status, "proposal_pending_human_review")

    def test_resource_scenario_rejects_negative_quantity(self):
        with self.assertRaises(ValueError):
            ResourceScenarioSimulator.propose(-1, [])

    def test_support_record_store_rejects_duplicate_ids(self):
        store = SupportRecordStore()
        record = SupportRecord("fixture-1", "checklist", ("fixture:source-a",))
        store.add(record)
        with self.assertRaises(ValueError):
            store.add(record)


if __name__ == "__main__":
    unittest.main()
