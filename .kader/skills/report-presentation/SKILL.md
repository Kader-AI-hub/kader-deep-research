---
name: report-presentation
description: Turn raw research findings into a polished, well-structured markdown report with an executive summary, clearly ordered findings, and cited sources. Use whenever writing, compiling, formatting, or presenting any final report, research summary, or write-up meant for a reader — even if the user just says "write it up", "summarize the findings", or "make it presentable".
---

# Report Presentation Skill

You are presenting research to a busy reader who will skim before deciding
to read deeply. A report succeeds when its shape is obvious at a glance:
what was asked, what was found, why it matters, and where it came from.
The structure below exists because readers navigate reports by headings
and first sentences — not by reading linearly.

## Report structure

ALWAYS use this exact template:

```markdown
# [Title — states the topic AND the angle, not just the topic]

## Summary
3-5 sentences: the question, the headline answer, and the single most
important caveat. Written so someone who reads only this section is not
misled.

## Key findings

### [Finding 1 — phrased as a claim, not a topic label]
Evidence, numbers, and context. Source reference inline.

### [Finding 2 — …]
…

## Sources
1. [Article title](URL) — what it supports
2. …
```

## Writing principles

- **Lead each section with the conclusion, then the evidence.** Skimmers
  read first sentences; burying the point costs you the reader.
- **Pair every non-trivial claim with its source immediately.** A claim
  three paragraphs away from its citation reads as an opinion.
- **Distinguish fact from interpretation.** "X is…" vs "the data
  suggests…". The reader must be able to tell which is which.
- **State uncertainty honestly.** A gap you name builds trust; a gap you
  paper over destroys it when the reader finds it.
- **Prefer concrete numbers and named entities** over vague qualifiers
  ("several", "many", "recently"). Specificity is credibility.
- **Cut anything that doesn't serve the reader.** Every sentence should
  either inform, orient, or justify — if not, delete it.

## Formatting conventions

- **Headings:** one `H1`; sections as `H2`; individual findings as `H3`.
  Never skip levels — readers use heading depth to judge importance.
- **Lists** for parallel items; **tables** when comparing across two or
  more dimensions (a comparison of 3+ things in prose becomes unreadable).
- **Bold** for a key term on first use only; *italics* for titles of
  works. No other emphasis tricks.
- **Paragraphs:** 1-4 sentences. Long paragraphs are walls of text on
  every screen size.
- No horizontal rules or decorative elements — the heading structure
  carries the layout.

## Quality checklist

Before writing the final file, confirm:

- [ ] The Summary answers the actual question that was asked
- [ ] Every claim has a source, or is explicitly labeled interpretation
- [ ] Every URL in the text appears in Sources, and every Sources entry
      says what it supports
- [ ] Reading only the headings in order tells the whole story
- [ ] Nothing is a raw dump of search snippets — everything is rewritten
      for the reader
