# 03 — author is the model, committer is the operator

```
GIT_AUTHOR_NAME=deepseek-v4.1-flash-1017  GIT_AUTHOR_EMAIL=…@dsh.invalid
GIT_COMMITTER_NAME=m0nk111               GIT_COMMITTER_EMAIL=…@users.noreply.github.com
```

**How GitHub shows it:** the commit list shows the model as the author, and the commit page reads
"deepseek-v4.1-flash-1017 authored and m0nk111 committed".

**Good for:** maximally explicit — nobody can miss who wrote it.
**Costs:** the author field is the accountability field, and the operator's account still pushed
it; author-based filters, blame-ownership and contribution graphs stop matching reality. The model
has no GitHub account, so the avatar is blank and links go nowhere.
