# Portable SDD methodology

## Purpose

Turn a request into reviewable, scoped, and verifiable work. Match the depth of the process to the change's risk, size, and uncertainty.

## Workflow

```mermaid
flowchart TD
    A[Request] --> B[Clarify goal, users, and boundaries]
    B --> C[Specify requirements and acceptance criteria]
    C --> D{Spec approved?}
    D -- No: revise --> C
    D -- Yes --> E[Plan solution and verification]
    E --> F{Plan approved?}
    F -- No: revise --> E
    F -- Yes --> G[Break down tasks and dependencies]
    G --> H{Execution authorized?}
    H -- No --> I[Wait for configured gate]
    I --> H
    H -- Yes --> J[Implement within scope]
    J --> K{Did scope change?}
    K -- Yes --> C
    K -- No --> L[Run verification]
    L --> M{Acceptance criteria pass?}
    M -- No --> J
    M -- Yes --> N[Record evidence, update docs, and close]
```

1. **Clarify:** identify the goal, users, constraints, assumptions, and open questions. Separate facts from hypotheses.
2. **Specify:** describe the needed outcome, testable criteria, and boundaries. Avoid choosing technology before understanding the requirements.
3. **Plan:** explain how to meet the spec, relevant alternatives, dependencies, risks, and verification.
4. **Break down:** create small tasks with acceptance criteria, expected files/components, dependencies, and completion evidence.
5. **Authorize:** use the gate configured by the project. It may require human approval, an issue in a ready state, or another explicit signal. A checklist alone does not grant authorization.
6. **Implement:** stay within the approved scope. If requirements change, update the spec/plan and obtain any required approval before expanding the work.
7. **Verify and close:** run the agreed checks, record results and outstanding work, update affected documentation, and close the tracker item according to its rules.

## Working rules

- Each task delivers an observable result and has a concrete way to verify it.
- Record dependencies and file/component ownership before parallelizing. Do not edit shared state concurrently.
- Keep one canonical source for each decision. The tracker may govern status and ownership; documents preserve requirements and evidence.
- Exploration and review agents are read-only when the project says so. The coordinator remains responsible for integrating results.
- Do not infer approval, access, tool availability, or actual tool usage from a recommendation.
- Do not take external, irreversible, or costly actions without sufficient user and project authorization.
- Do not hide uncertainty, verification failures, or unfinished work.

## Configure the gates

Each project should record in its constitution or local configuration:

- which changes need a full spec, mini-spec, or fast path;
- who approves specs, plans, tasks, and scope changes;
- which tracker is used, if any, and the source of truth for status/ownership;
- how branches, commits, reviews, merges, and releases are authorized;
- which checks and thresholds apply to each change type;
- which actions need additional approval and which actions are prohibited.

Examples in this kit do not replace existing policies or grant permissions. Resolve any conflict with the responsible person before acting.

## Definition of done

A task is done when it meets its acceptance criteria, passes required checks, records evidence and outstanding work, and updates affected documentation. Do not mark a checkbox complete without evidence.

## Process levels and gates

The local policy is the project constitution. Suggested defaults: lightweight uses a mini-spec with scope, acceptance and verification; standard uses spec, plan and tasks; strict adds risks, recovery, independent review and revision-bound approvals. A fast path must be explicitly allowed by local policy. Record waived gates; unclear authorization is not permission.

## Revisions and task states

Material changes invalidate affected approvals. Return affected documents to Draft or In Review and obtain renewed authorization when required. Suggested states: Proposed → Ready → In Progress → In Review → Done; reopen when verification fails. Ready does not grant authorization unless policy explicitly says so. Resolve overlapping ownership before continuing parallel work and verify integrated results.
