# 05 — the model in the subject line

```
[deepseek-v4.1-flash-1017] test(attribution): 05 — model in the subject line
```

**How GitHub shows it:** visible in the commit list and in every `git log --oneline`, with no
metadata tricks at all.

**Good for:** impossible to miss, survives copy-paste into a chat, shows up in squash-merge titles.
**Costs:** the subject is the one line meant to say *what changed*; a tag pushes the actual
description right, and subject lines truncate around 50–72 characters.
