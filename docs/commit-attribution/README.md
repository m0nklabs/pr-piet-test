# Commit attribution — every form a model name can take

Eight ways to record *which model wrote a commit*, each demonstrated by a real commit on this
branch. Nothing here is merged: this branch exists so the operator can pick a preference.

| # | form | in the commit list | machine-readable | truthful about accountability | file |
|---|---|---|---|---|---|
| 01 | `Model:` trailer | no | yes, `git log --grep` | **yes** — author stays the operator | [01](01-model-trailer.md) |
| 02 | `Co-authored-by:` trailer | **yes** (second avatar) | yes | borderline — claims co-authorship | [02](02-co-authored-by.md) |
| 03 | author = the model | **yes** | yes | no — the operator's account still pushed it | [03](03-model-author.md) |
| 04 | author = `nickname (model)` | **yes** | no (free-form) | no | [04](04-nickname-plus-model.md) |
| 05 | subject prefix `[model]` | **yes** | yes | yes | [05](05-subject-prefix.md) |
| 06 | `Assisted-by:` trailer | no | yes | yes, and precise | [06](06-assisted-by.md) |
| 07 | `Agent:` + `Model:` + `Generated-by:` | no | yes, three facts | yes | [07](07-agent-model-triple.md) |
| 08 | prose in the body | no | no | yes, with room for nuance | [08](08-body-prose.md) |

## How to look at it

Each commit below adds exactly one file, and its message *is* the form being demonstrated. Open the
commit list and compare what you can see without clicking: only 02, 03, 04 and 05 announce
themselves there; 01, 06, 07 and 08 need the commit opened.

## Variants deliberately not demonstrated

- **`Signed-off-by: <model>`** — the DCO is the author's legal assertion that they may submit the
  code under the project licence. A model cannot assert that; do not use it.
- **A dedicated bot account as author** — the cleanest rendering (real avatar, real link), but it
  needs a second GitHub identity with its own tokens, and it still says "a bot", not which model.
- **`X-`-prefixed custom trailers** (`X-Model:`) — works, but reads as private metadata and gets
  stripped by some tooling. `Model:` carries the same information without the prefix.

## The trade-off in one line

Only form 05 keeps all three at once: visible in the commit list, greppable, and the author field
still says who is accountable. Forms 01, 06 and 07 are equally honest and greppable, but stay
invisible until the commit is opened. Forms 02, 03 and 04 buy visibility by spending the author
field or by claiming co-authorship, and 08 is readable but neither greppable nor visible.
