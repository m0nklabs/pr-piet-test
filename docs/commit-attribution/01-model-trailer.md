# 01 — `Model:` trailer, author stays the operator

**Commit metadata:** author and committer are the operator; the model is named in a body trailer.

```
test(attribution): 01 — Model: trailer, author stays the operator

Model: deepseek-v4.1-flash-1017
Model-Route: openrouter/deepseek/deepseek-v4.1-flash-1017
```

**How GitHub shows it:** the commit list is unchanged (no second avatar, no extra name). The
trailer is visible in the commit body and through `git log --grep='Model:'`.

**Good for:** git history stays truthful about who is accountable; the attribution is greppable
and machine-readable; works in every tool, offline and through the API.
**Costs:** invisible in the GitHub UI unless the reader opens the commit.
