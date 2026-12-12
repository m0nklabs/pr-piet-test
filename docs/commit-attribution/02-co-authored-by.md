# 02 — `Co-authored-by:` trailer (author stays the operator)

```
test(attribution): 02 — Co-authored-by: trailer, model shown as second author

Co-authored-by: deepseek-v4.1-flash-1017 <deepseek-v4.1-flash-1017@dsh.invalid>
```

**How GitHub shows it:** two author entries on the commit — the operator's avatar plus a generic
avatar with the model name, in the commit list and on the commit page.

**Good for:** visible without opening the commit; GitHub's own mechanism, so no tooling work.
**Costs:** it claims **co-authorship**, which for a model is a convention, not a fact — and it is
applied to every commit, even one where the model typed a single line.
