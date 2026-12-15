# Install and verify

Each folder is one independent skill. Use a platform that supports a `SKILL.md` entrypoint and optional `agents/openai.yaml` metadata; installation UI varies by platform.

1. Download one folder or its individual ZIP.
2. Inspect `SKILL.md`, optional `references/`, metadata and assets before import.
3. In a compatible skill manager, import the folder/ZIP; verify the exact displayed skill name.
4. Trigger it with a **synthetic** test from [TESTING.md](TESTING.md) before supplying private source material.
5. Do not assume that installing these four skills installs any model, external tool or translation server.

## Trigger examples

- `Use ste-master to plan an evidence-bound translation of these authorized Chinese passages.`
- `Use ste-author-dna to profile rhetorical patterns in these supplied excerpts.`
- `Use ste-glossary to resolve these source-specific Chinese-English scholarly terms.`
- `Use ste-quality-review to compare this Chinese source and English candidate, citing exact spans.`

## Limitations

The distribution is not installed in other users' accounts merely because its files validate locally. Confirm actual installation and invocation in the target assistant product.
