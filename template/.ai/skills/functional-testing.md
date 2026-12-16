# Skill: Functional Testing

- **Name:** Functional Testing
- **Description:** Evaluate user-visible behavior against approved criteria.
- **Triggers:** QA, user acceptance, teste funcional, regressão, aceite
- **Load with rules:** STANDARDS.md

## Process

1. Plan independently from the approved brief. Map each criterion to a case.
   Include a representative use, a boundary or error, and a regression.
2. Confirm the environment and candidate. Use synthetic fixtures and record
   the exact conditions. Reproduce a reported bug on the baseline if possible.
3. Exercise the reviewed change through its public interface. Unit tests
   support the report but cannot substitute for observing the behavior.
4. Return steps to reproduce, expected and observed results and evidence.
   Do not edit the candidate to make a test pass.

| Criterion | Setup and action | Expected | Observed | Evidence | Verdict |
| --- | --- | --- | --- | --- | --- |

Use `fail` for a demonstrated defect, `blocked` for missing coverage or
unavailable prerequisites, and `pass` only when all required cases pass
on the same candidate. Retest fixes and affected regressions.
