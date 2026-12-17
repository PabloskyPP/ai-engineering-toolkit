# Universal Agent Rules

Follow these rules before loading specialist instructions:

1. Understand the repository and the task before editing.
2. Read only relevant documentation and affected callers.
3. Plan the smallest complete change and identify its tests.
4. Reuse existing helpers and project conventions.
5. Implement without speculative options or dependencies.
6. Run relevant tests, static checks, and a diff review.
7. Do not copy upstream repositories or expose secrets.
8. Do not commit or publish unless the user approves.

Load platform-specific rules only when needed:

- Architecture: `docs/architecture.md`
- Skill catalog: `skills/README.md`
- Token rules: `docs/token-optimization.md`
- Source provenance: `MANIFEST.yaml`

