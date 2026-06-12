# Output Format

Use these formats as compact defaults. Keep headings, but compress rows and bullets for small tasks. Omit Review Decision only when no adversarial reviewer gate ran; mention why in Final.

## Plan

| Area | Decision |
| --- | --- |
| Goal | concrete objective / goal id if available |
| Public behavior | first public behavior test |
| TDD slice | RED -> GREEN target |
| Reviewers | selected reviewer roles and why |
| Verification | focused tests and repo gates |

## Self Review

| Check | Result | Evidence |
| --- | --- | --- |
| Style contract | pass / issue | repo style rules checked |
| Clean architecture | pass / issue | boundary, public interface, or ownership preserved |
| Radical minimalism | pass / issue | removable line/arg/helper/branch/abstraction checked |
| Consistency | pass / issue | nearest pattern inspected/reused |
| Tests/docs | pass / issue | public behavior tests and docs synced |

## Review Decision

| Reviewer | Feedback | Decision | Evidence |
| --- | --- | --- | --- |
| self-review | ... | apply / reject | ... |
| selected reviewer | ... | apply / reject | ... |

## Final

Changed:
- ...

Verified:
- command/result
- command/result

Review:
- self-review result
- selected reviewer feedback applied/rejected
- skipped reviewers with reason

Goal:
- complete / still open / blocked

Notes:
- unverified items
- labeled inference only when needed
