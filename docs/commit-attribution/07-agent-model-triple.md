# 07 — `Agent:` plus `Model:` plus `Generated-by:`

```
test(attribution): 07 — agent, model and tool named as separate trailers

Agent: Peilstok (session-fec868e2)
Model: deepseek-v4.1-flash-1017
Generated-by: DeepSeek Harness 0.2.3
```

**How GitHub shows it:** body only, but three separate facts stay separable: which **session**,
which **model**, which **tool**. A script can group by model or by tool without parsing prose.
**Good for:** the most precise option — the session id is the thing that actually lets a human find
the transcript.
**Costs:** three lines on every commit; more ceremony than most projects want.
