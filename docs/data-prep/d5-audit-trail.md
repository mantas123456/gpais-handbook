---
step: D5
status: draft
last_checked: 2026-12-11
facts: []
---

# D5 An audit trail for every tonne

## In one sentence

Keep enough that anyone can walk a reported tonne back to the bytes it came
from: the file, the row, the weight, the rule, and who signed it.

## What "traceable" means here

The same idea as metrological traceability in a laboratory: an unbroken chain
of documented steps from the result back to its references.

| Link | What to keep |
|---|---|
| Source file | The file as received, stored under its SHA-256 hash, never edited. A corrected file is a new file. |
| Source row | Which file, sheet and row each record came from |
| Packaging weight | The product-unit list export (by hash) and the line used, with its dates |
| Rules | The company's configuration version used for the run |
| Decisions | Each match decision: who, when, why |
| Checks | The results of [D3](d3-checks-before-filing.md), each warning's note |
| Sign-off | Who approved, when |
| Upload | What was sent, and GPAIS's own export afterwards, compared |

## Why a hash

Re-hash the stored file later. If it still gives the same SHA-256, the bytes
are the ones you used. If not, you know at once, and you restore from backup.

## Reproducibility

The same input files, the same packaging list and the same configuration must
give the same journal, byte for byte. If a change to your process would make
last year's figures come out differently, keep the old version for last year.

## Sources

- JCGM 200:2012, *International vocabulary of metrology* (VIM), definition of
  metrological traceability (2.41), for the idea, not GPAIS rules:
  [BIPM](https://www.bipm.org/en/committees/jc/jcgm/publications).
