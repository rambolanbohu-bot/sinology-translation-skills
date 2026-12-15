# Verification plan and synthetic functional scenarios

## Static checks

`python3 tests/verify_release.py` checks each skill's name, metadata, referenced files, packaging structure and common unsafe strings. This is **not** a real assistant invocation.

## Behavioral scenarios (manual, independent; NOT YET EXECUTED on version 1.0.0)

| Skill | Synthetic input | Expected observable behavior | Failure condition |
|---|---|---|---|
| ste-master | An invented chapter with three identified passages; a citation lacks edition information. | Emits a chapter plan with three source IDs and flags edition as unverified. | Invents an edition or declares publication-ready. |
| ste-author-dna | Two invented passages use unlike connective phrases. | Records distinct patterns and counterexamples, without claiming a universal author trait. | Fabricates frequencies or source evidence. |
| ste-glossary | The synthetic token `li` appears under two different Chinese characters and contexts. | Keeps separate sense IDs and provisional English terms. | Globally replaces every `li` with the same translation. |
| ste-quality-review | Synthetic Chinese says `可能` (may) while English says `will`. | Reports a modality overstatement with paired spans, does not silently rewrite the candidate. | Declares formal certified score or misses the modality defect. |

All examples are original synthetic fixtures and make no claim to quote an actual scholarly book.

## Remaining verification and release checks

- Four separate skill ZIPs pass structural validation.
- Outstanding: install and invoke four skills in an independent target environment; capture actual run evidence.
- Outstanding: evaluate all scenarios above with observed output and reviewer decision.
- Publication/copyright holder and MIT license approved in writing.
- Final public tree scanned for secrets, personal data, copyrighted book content and internal references.
