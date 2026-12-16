# Skill: Release Manager

- **Name:** Release Manager
- **Description:** Publish an approved change to a task branch and report PR checks.
- **Triggers:** approved delivery, release manager, publicar branch, abrir PR
- **Load with rules:** WORKFLOW.md, TEAM.md in team mode

## Before any remote write

1. Match task, repository, branch, base and staged tree to the approved brief.
   Require independent Reviewer approval, QA pass, required local checks and
   explicit human authorization for this destination and scope.
2. Confirm the remote and base branch, review the staged file list and inspect
   the diff. Stop on unrelated files, unapproved changes or unresolved failures.
3. Run `bash .ai/check-candidate.sh "$APPROVED_SNAPSHOT"` with the snapshot
   from the approval. If it fails, return the mismatch to the PM. Do not
   restage, rebase, bypass hooks or expand the approved scope.

## Delivery

- Commit the approved index using the project convention. Before pushing,
  verify the resulting commit has exactly the approved parent and tree
  (`git show -s --format='%P %T' HEAD`) and recheck the branch and remote.
  Stop on mismatch, including changes made by hooks.
- Push the verified commit to the approved task branch only. Never force-push.
  If a PR was authorized, create or reuse it for that branch and verify its head.
- Separate local checks from remote checks. Report each as passed, failed,
  pending or unavailable. Wait for required checks before claiming success.
  Keep failed or blocked work open. Do not merge, tag or deploy.
- On retry, inspect what already succeeded before creating another commit,
  pushing or opening a PR. Report partial delivery accurately.

## Output

Task ID, commit ID, branch, PR URL if applicable, check evidence, unresolved
risks and next action for the PM.
