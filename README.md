# Sinology Translation Skills

Four reusable, evidence-first assistant skills for planning, terminology, authorial voice and quality review in Chinese-to-English scholarly sinology translation.

**Version 1.0.0:** initial open-source distribution. Local structural checks passed; independent installation and behavioral tests have not yet been executed.

## Skills

| Folder | Purpose |
|---|---|
| `ste-master` | Coordinate book, chapter and passage-level translation planning and evidence handoffs. |
| `ste-author-dna` | Build evidence-backed author style profiles and English rendering guidance. |
| `ste-glossary` | Reconcile Chinese-English terms by contextual sense and provenance. |
| `ste-quality-review` | Review eight qualitative quality dimensions and produce a traceable defect register. |

Each folder includes `SKILL.md`, `agents/openai.yaml` and a newly drawn vector icon. The reviewer skill also includes a public qualitative reference guide.

## Installation

See [INSTALL.md](INSTALL.md). Install each skill folder independently in a compatible assistant environment. No private data, model credentials, remote services or paid APIs are included or required.

## Example workflow

1. Supply an authorized chapter with stable passage IDs and its source edition.
2. Run `ste-master` to produce a passage plan and identify context or evidence gaps.
3. Run `ste-author-dna` and `ste-glossary` on the same authorized passages to produce provisional author-style and terminology recommendations.
4. Use a separately chosen translation engine or translator to prepare a candidate.
5. Run `ste-quality-review` against the source and candidate. Independently verify scholarly claims and publication rights.

## Scope and limitations

These are **instruction skills**, not an integrated translation engine, proprietary research database or installed MCP server. They do not contain copyrighted source books, private historical research, closed-source software or credential material. They do not independently establish scholarly accuracy or publication rights.

## License

[MIT License](LICENSE). Copyright (c) 2026 Lanbo Hu.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Public contributions must use material contributors are permitted to share.
