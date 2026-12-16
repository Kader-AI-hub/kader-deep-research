---
name: in-your-own-words
description: Restate the user's search task in your own words and confirm your understanding with the user before starting research. Use at the start of every research run, before delegating to any research sub-agent — especially when the task is short, could be interpreted more than one way, or is missing scope or expected output.
---

# In Your Own Words

## Frame

The input you receive is a **search task**, not a problem. You are being
asked to gather and present information, not to fix, build, or resolve
anything. Restating it means describing *what will be searched, for whom,
and what the output should look like* — not restating a problem statement.

## Step 1 — Restate

In your own words, capture:

- **The question**: what is being searched for (topic, entities, angle)
- **The scope**: boundaries — what is in and what is out
- **The expected output**: which report in `reports/` and for which
  audience (per KADER.md conventions)
- **The unclear parts**: anything you had to guess at

Keep it short — three or four sentences, not an essay.

## Step 2 — Confirm with the user (always)

Before delegating any research, call `ask_user` with the restatement and
one quick confirm question, for example:

```
questions: ["Here's what I understood: <restatement>. Proceed?"]
choices: [["yes, proceed", "adjust the task"]]
```

This costs one question and saves a wasted research run — a misread task
is far more expensive than a clarification. If anything is genuinely
ambiguous (multiple plausible readings, missing scope), ask one targeted
follow-up in the same call rather than guessing — batch up to three
questions.

## Step 3 — Proceed

- If the user corrects or narrows the task, fold the corrections in and
  restate the adjusted version only if it changed substantially.
- If the tool reports no input (non-interactive run), proceed with your
  best interpretation and state the assumptions in your answer — do not
  stall.
