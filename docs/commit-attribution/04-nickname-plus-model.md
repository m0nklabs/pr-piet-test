# 04 — session nickname plus model in the author name

```
GIT_AUTHOR_NAME='Peilstok (deepseek-v4.1-flash-1017)'
GIT_AUTHOR_EMAIL='deepseek-v4.1-flash-1017@dsh.invalid'
```

**How GitHub shows it:** one author entry reading `Peilstok (deepseek-v4.1-flash-1017)` — the name
carries both the session that did the work and the model behind it.

**Good for:** readable in the commit list with no trailer and no convention needed; names the
session, which is what a human actually wants to find.
**Costs:** the same author-field problem as 03, plus a free-form name that no tool can reliably
split; long names truncate in the list.
