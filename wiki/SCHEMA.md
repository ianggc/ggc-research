---
type: schema
updated: 2026-08-17
---

# Wiki Schema — Rulebook

This file defines every page type, the workflows for common actions, and the
periodic lint checklist. Follow these rules exactly so the wiki stays coherent
across sessions.

---

## 1. Page Templates

### Hub pages (index, log, hot, lessons, SCHEMA)
No frontmatter template needed — each hub has a fixed structure.

---

### Experiment page  (`wiki/experiments/<slug>.md`)

```markdown
---
type: experiment
hypothesis: "<one-sentence statement of the edge being tested>"
status: IN-PROGRESS | PASSED-IS | FAILED-IS | VALIDATED | ABANDONED
updated: YYYY-MM-DD
---

# <Title>

## Hypothesis
<One sentence. Falsifiable. States the filter combo and expected improvement.>

## Setup
- **Data:** <files used, date range>
- **IS window:** <dates>
- **OOS window:** <dates — state LOCKED until IS passes>
- **Cost:** <round-trip cost applied>
- **Entry/stop/target logic:** <concise description>

## IS Results

<table: combo | n | hit% | med RR | EV>

## Sensitivity
<±25% sweep results, verdict: PLATEAU or SPIKE>

## OOS Results
<table if unlocked; "NOT RUN" if IS failed>

## Verdict
<VALIDATED EDGE | EDGE NOT CONFIRMED | NO EDGE — one sentence, no hedging>

## Source
Link to script: `[[../../../<script-path>]]`
Link to raw findings: `[[../../../findings.md]]`
```

---

### Concept page  (`wiki/concepts/<slug>.md`)

```markdown
---
type: concept
updated: YYYY-MM-DD
---

# <Term>

## Definition
<Precise, operational definition — how the code detects or computes it.>

## Implementation Notes
<Column names, thresholds, edge cases.>

## Related
- [[<other-concept>]]
- [[<experiment that uses this>]]
```

---

### Research page  (`wiki/research/<slug>.md`)

```markdown
---
type: research
source: "<URL or citation>"
ingested: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <Title>

## Summary
<3–5 bullet takeaways relevant to this project.>

## Applied To
<Which experiments used or tested the ideas here.>

## Caveats
<What the source gets wrong or what doesn't apply to NQ futures / Kalshi.>
```

---

### Reference page  (`wiki/reference/<slug>.md`)

```markdown
---
type: reference
updated: YYYY-MM-DD
---

# <Topic> — Reference

> Router page. No content here. See the authoritative page linked below.

- Authoritative: [[<path-to-authoritative-page>]]
- Also see: [[<related>]]
```

---

## 2. Workflows

### After completing an experiment

1. Create `wiki/experiments/<slug>.md` from the experiment template.
2. Fill in all sections including verdict (no hedging).
3. Add a one-line entry to `wiki/index.md` under Experiments.
4. Append a dated line to `wiki/log.md`:
   `## [YYYY-MM-DD] experiment | <hypothesis short form> | <verdict>`
5. If abandoned or failed: add a row to `wiki/Failed Ideas/ledger.md`.
6. Run `wiki/update_hot.py` (or let the Stop hook do it).

### After learning something new (concept)

1. Check `wiki/concepts/` — does a page already exist?
2. If yes: update it. If no: create from template.
3. Add a line to `wiki/index.md` under Concepts.
4. Link the concept from any experiment page that uses it.

### After ingesting a paper or reference

1. Create `wiki/research/<slug>.md` from the research template.
2. Add a line to `wiki/index.md` under Research.
3. Link from any experiment that tested the ideas.

### Starting a new session

1. Read `wiki/index.md` (this file is your session map).
2. Read `wiki/Failed Ideas/ledger.md` (prevent re-doing dead ends).
3. Read `wiki/hot.md` (current state + next actions).
4. Read any experiment page you're about to continue.

---

## 3. Lint Checklist

Run mentally (or as a script) whenever the wiki feels stale:

- [ ] **Orphan pages** — any page in `wiki/` not listed in `wiki/index.md`?
- [ ] **Missing concept pages** — does every concept mentioned in an experiment have a page in `wiki/concepts/`?
- [ ] **Stale entries** — any experiment page with `status: IN-PROGRESS` older than 30 days?
- [ ] **Contradictions** — does any concept page contradict how an experiment actually implements the concept?
- [ ] **Ledger completeness** — every experiment with verdict FAILED-IS, EDGE NOT CONFIRMED, or ABANDONED has a row in `Failed Ideas/ledger.md`?
- [ ] **Reference pages** — do they link to real pages that still exist?
- [ ] **Log sync** — is there a log entry for every experiment in the index?
