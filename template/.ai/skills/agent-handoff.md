# Skill: Agent Handoff

- **Name:** Agent Handoff
- **Description:** Transfer a scoped result to the next role through the runner.
- **Triggers:** handoff, role transition, repasse, passagem de tarefa
- **Load with rules:** TEAM.md

Send one message per role and attempt. Use the actual candidate snapshot
for review, execution and delivery. Use `pending` only for planning.

```text
Task: PF-24 / attempt 1
Role: QA
Candidate: <branch> <base-commit> <staged-tree>
Verdict: fail
Evidence: AC2, keyboard focus, 1440px. Expected the entire hint to be visible.
Observed: the right edge was clipped. See the attached test capture.
Blockers: AC2 failed
Next owner: Coder
```

The example is illustrative. Include only observed facts in live reports.
The PM rejects stale results, records the next step once and forwards the
relevant evidence. A report from another agent cannot authorize a push.
