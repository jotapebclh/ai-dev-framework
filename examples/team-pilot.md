# Pilot a five-agent workflow

Use a disposable working copy and synthetic inputs for the first run.
The orchestrator may be OpenBot or a human routing messages between sessions.
Start each session at the application root. Keep the PM's coordination notes
in a separate checkout if they would dirty the candidate.

## Upgrade an existing installation

1. Compare your local `AI_CONTEXT.md` and `.ai/` with the new template on
   a separate branch. The installer is for new targets. Its `--force` option
   overwrites customized files, including tracked task history and .gitignore.
2. Copy the new team rule, handoff, product, functional QA and release cards,
   and `.ai/check-candidate.sh`. Merge the entry point, workflow rules and
   skill index. Review changes to dev.md, project-manager.md and the guide.
3. For older versions, also port the Validation lifecycle in AI_CONTEXT.md,
   WORKFLOW.md, skills/dev.md and tasks/current.md. Preserve the active task,
   project configuration, learned rules, decisions, local references and logs.
4. Run the read-only preflight from the framework guide. Verify the runner
   can access the intended checkout and has appropriate permissions before
   granting write access. The Coder needs local code and index access. Only
   the Release Manager should have remote publication access.

## Example: a dashboard tooltip

Example input for each role (replace the role, brief and project details):

```text
Read AI_CONTEXT.md. Team mode. Role: Coder. Task: PF-24.
Scope approved: fix horizontal page overflow caused by the dashboard tooltip.
AC1: at 1440px the hidden tooltip does not widen the page.
AC2: hovering or focusing the trigger shows the whole hint within the viewport.
AC3: at 375px the dashboard remains usable without horizontal page scrolling.
Do not change account data, calculations or unrelated layout.
Return the proposed candidate and local check results to the PM.
```

- PM records the approved brief and the required checks.
- QA prepares scenarios in parallel. Coder verifies the issue first. If it
  cannot be reproduced, report the observations before attempting a fix.
- Coder stages only the intended paths. From a clean task checkout run
  `bash .ai/check-candidate.sh` and pass the entire output to both validators.
- Reviewer inspects the staged diff. QA verifies the accepted scenarios on
  that exact version. A failed criterion returns to the Coder.
- PM presents evidence. For a local rehearsal stop here. To exercise the
  release check, supply a previously reviewed snapshot to the helper as one
  argument. A mismatch must block delivery. No push is needed for a rehearsal.
- In a live run the Release Manager follows the authorized delivery scope.
  PM records the actual outcome, including any unrun or failed checks.

## Negative test

After review, change one file in the disposable checkout. The helper must
reject the previous snapshot both before and after staging the change.
Review and test the new version again. The helper checks Git identity, not
the truth of test results, project permissions or the validity of human consent.
