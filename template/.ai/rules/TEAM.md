# Team pilot

Opt in explicitly for one task per repository. Without this opt-in, use
the individual workflow. The runner routes work and enforces access.
A role name is not a permission. The PM drafts the scope. Other roles stop and ask the PM if the
assignment, repository, task ID or approved scope is missing or inconsistent.

## Ownership

| Role | Owns | Returns |
| --- | --- | --- |
| PM (Product / Project Manager) | Scope, dependencies, priority, criteria and shared state | Approved brief and current decision |
| Coder | Implementation, developer tests and the staged candidate on a task branch | Change summary, candidate ID, checks and limitations |
| Reviewer | Independent technical inspection of the candidate | Findings with location, severity and verdict |
| QA (Tester) | Functional scenarios and independent execution against that candidate | Expected vs. observed results per criterion |
| Release Manager | Final consistency check, authorized commit, push and PR | Branch, commit, PR, check results and remaining risks |

Only the PM writes `.ai/tasks/`, `.ai/decisions/` and `.ai/rules/LEARNED.md`.
Other roles propose updates. Keep PM notes in the coordination checkout
separate from the Coder's working directory, or keep candidate changes
explicitly scoped and exclude coordination notes from the candidate.
Do not copy secrets, private datasets or full logs into reports.

Use runner messages for handoffs. Each message identifies the task, role,
candidate (or pending), verdict, evidence, blockers and next owner.
See [examples](../skills/agent-handoff.md). Keep each role's response separate.
If parallel execution is unavailable, run the same steps sequentially.

## One task from request to PR

1. **PM** reads the external task or local backlog and checks `current.md`.
   If another task is active, stop. Keep the source link and one technical
   brief, not a second priority queue. Define scope, exclusions, numbered
   acceptance criteria and required checks. Ask the user to approve scope
   before implementation. Record the task ID, branch and next owner.
2. **Coder and QA** can start together after approval. QA designs scenarios
   from the brief. The generalist Coder loads applicable Tier 2 rules and
   selects a specialized skill only when needed. Verify the project commands
   locally. Stage only intended paths, including new files, on a dedicated
   branch. Keep all tracked changes staged and untracked files out of the checkout. Do not commit or push. Send the candidate ID to the PM.
3. **Reviewer** inspects the full staged change against its base, relevant
   architecture, security, configuration, tests and project conventions.
   Use `code-review.md`. Report `approve`, `changes-requested` or `blocked`.
   The PM sets `In Review`. The Reviewer does not fix or self-approve code.
4. **QA** runs the planned cases on the reviewed candidate after technical
   approval. Use `functional-testing.md`. Keep test data isolated. Return
   `pass`, `fail` or `blocked`. Test code that must ship goes through the
   Coder and creates a new candidate. Never count an unrun check as passed.
5. **PM** sets `Validation` when both verdicts are positive for the same
   candidate. Present results, risks, target repository, branch and revision.
   Ask for acceptance and explicit publication permission. One reply may
   cover both when it clearly says so. Delegating tests alone never authorizes
   publication. Record a local-only decision if that is the requested scope.
6. **Release Manager** follows [release-manager.md](../skills/release-manager.md).
   Stop at a PR and checks. No merge, tag or deployment. Missing integration
   checks must be reported as unavailable, never as a green build.
7. **PM** closes only after explicit validation or delegated acceptance under
   AI_CONTEXT.md and the requested delivery outcome. If a PR was requested,
   record its URL and the required check outcomes before closing. Record one
   entry in `completed.md` and reset `current.md` to Idle. An open PR is not a
   merge. Do not count the same task twice on retries.

## Failure paths

- A requirement is ambiguous: PM resolves it with the user and re-approves
  any changed scope. A new scope invalidates prior acceptance.
- Review or test fails: return to `In Progress` with a reproducer. The Coder
  fixes the problem, then repeat review and affected acceptance tests.
- Wrong revision, missing evidence, unavailable environment or missing access:
  set `Blocked` with the next unblock step. Never invent a result.
- Any change to branch, base or staged content invalidates both verdicts and
  permission to publish. Check the candidate before and after testing.
- A remote check fails: leave the PR open, report the failure to the PM and
  re-enter the correction loop. On retry, inspect the existing commit and PR.

## Candidate identity

Use the repository, task ID and a Git snapshot: branch, full HEAD commit
and staged tree ID. The tree covers new staged files as well as modifications
and deletions. A branch name or HEAD alone cannot identify uncommitted work.

From the task checkout, run `bash .ai/check-candidate.sh`. Review the staged
diff as well as the ID. Before publishing, pass the exact previously approved
snapshot as **one quoted argument** to the same command. A zero exit checks
local consistency only. Verify the approval independently through a trusted
channel. Never generate a fresh snapshot to stand in for an earlier approval.
