# AIoS Evaluation Preregistration Protocol (Draft / Template for v3.0.0)

- **Status:** Preregistration protocol template (evaluations not yet conducted)
- **Reference Snapshot:** Commit `27c70c2ca1773c226e69ce4ba4e9fce6a6a2ef19` (`preprint-2026-12-12` / `v3.0.0`)
- **Primary Context:** Japan / Japanese-language users under resource constraints

## 1. Four-Condition Comparison Design
- **Condition 1 (Search only):** No generative AI; fixed material packet and standard search tools only.
- **Condition 2 (Single AI + source verification):** One designated low-cost AI service; verify key claims against the packet or public primary sources.
- **Condition 3 (Unstructured multi-AI outputs):** Candidate outputs from multiple AI services with source verification, without a structured question-conversion step.
- **Condition 4 (Structured comparison / Suiten [AINP]):** Same candidate set and budget as Condition 3; retain agreements, disagreements, assumptions, and omissions, convert material disagreements into verification questions, and check against sources.

## 2. Contrasts and Hypotheses (H1-H4)
- **H1 (Condition 2 vs. Condition 1 — AI augmentation effect):** Does single AI with source verification improve time to acceptable quality or blinded rubric scores compared to search only?
- **H2 (Condition 3 vs. Condition 2 — Unstructured multi-output effect):** Does presenting unstructured multi-AI outputs improve error detection compared to single AI, or primarily increase verification workload and time?
- **H3 (Condition 4 vs. Condition 3 — AINP structured comparison value [Primary]):** Does structured comparison converting disagreements into verification questions increase embedded-error detection and primary-source coverage, and reduce critical defect rates, compared to unstructured multi-AI outputs?
- **H4 (Condition 4 vs. Conditions 2 & 3 — Cost/workload trade-off):** Do quality and safety changes from structured comparison outweigh increases in end-to-end time, TCO, and workload?

## 3. Multiplicity, Thresholds, and Falsification / Non-Adoption Criteria
- Primary endpoints are restricted to H3 error detection and primary-source coverage; H1, H2, and H4 are secondary.
- Multiple primary endpoints use hierarchical gatekeeping (fixed order) with pre-specified alpha allocation.
- **Falsification / Non-Adoption Gates:** Condition 4 is not adopted for the task type if (1) it does not outperform Conditions 2 and 3 on critical defect rate or embedded-error detection, or (2) end-to-end time, TCO, or workload increases beyond pre-specified practical tolerances without substantive quality/safety gains.

## 4. Outcomes, TCO, Negative Cases, and Governance
- **Metrics:** Time to acceptable deliverable and active human time (separated by stage), blinded rubric sub-scores, source coverage/misses, critical errors, incorrect adoption, rework, workload, TCO components (including review/preparation/training/hardware/power/maintenance/recovery), subgroup disparities, and negative cases (including near-misses).
- **Ethics & Reproducibility:** Pre-register dated protocol, hypotheses, falsification gates, and analysis plan before confirmatory testing; obtain ethics review and informed consent where human participants are involved; never make consent a condition of aid/service receipt; protect sensitive/restricted data.
