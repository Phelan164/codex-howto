# Contributing

Thank you for improving Codex How To.

By participating, you agree to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Before you start

- Search existing issues and pull requests for overlapping work.
- Keep changes focused on one learning outcome or reusable workflow.
- Open an issue first for major curriculum changes or new product surfaces.
- Never include private repository content, credentials, or production data.

## Ways to contribute

- Fix an unclear instruction, broken example, or outdated official source.
- Add one missing engineering case with a runnable exercise and verification.
- Report sanitized workflow evidence, including negative or inconclusive
  results.
- Use the [edition starter](resources/fork-an-edition.md) to adapt a focused
  team, stack, translation, or benchmark fork, then contribute generally useful
  improvements upstream.

Large stack-specific or organization-specific variants usually belong in a
fork. Keep the upstream guide focused on reusable engineering decisions.

## Local validation

The repository validator uses only the Python standard library. The routing
tests additionally require the pinned PyYAML dependency. From the repository
root, create an isolated environment:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r examples/hooks/model-routing/requirements.txt
```

Wiki provenance checks require full Git history. Use a normal full clone; if
your clone is shallow, fetch the history before validation:

```bash
git fetch --unshallow origin
```

Run the checks with the environment's interpreter:

```bash
.venv/bin/python scripts/validate_repo.py
.venv/bin/python scripts/build_benchmark_data.py --check
.venv/bin/python -m unittest discover \
  -s labs/engineering-playground/backend \
  -p "test_*.py"
.venv/bin/python -m unittest discover \
  -s scripts/tests \
  -p "test_*.py"
.venv/bin/python scripts/summarize_engineering_loop.py \
  examples/measurements/engineering-loop-runs.csv
.venv/bin/python skills/maintain-codex-wiki/scripts/wiki_lint.py .
.venv/bin/python -m compileall -q scripts labs/engineering-playground/backend
```

For a changed skill, also run the official `quick_validate.py` bundled with the
Codex skill creator.

For site changes, also follow [site verification](site/README.md#verification).
Update [compatibility tracking](COMPATIBILITY.md) when changing a product claim
or testing an example against a new Codex runtime. Record documentation review
and runtime testing separately; do not refresh unrelated verification dates.

## Content standard

Every tutorial contribution must include:

1. a concrete learner outcome;
2. prerequisites;
3. an exercise that avoids production credentials and destructive actions;
4. a verification step;
5. links to authoritative sources for product behavior;
6. a “last verified” date for version-sensitive claims.

Prefer runnable examples over broad advice. Label community conventions as opinions rather than product guarantees.

## Skill standard

Each skill must:

- use a lowercase, hyphenated folder name;
- contain `SKILL.md` with only `name` and `description` in frontmatter;
- use an imperative workflow;
- define workflow boundaries and observable output;
- keep detailed variants in one-level-deep `references/`;
- avoid embedded secrets, credentials, or destructive defaults;
- pass the repository validator and the official skill validator.
- demonstrate a measured workflow, safety, domain-knowledge, output-contract,
  or deterministic-tool advantage over a no-skill baseline.

Do not add a README inside a skill folder.

## Living-wiki standard

Wiki contributions must:

- reuse or add a stable record in `knowledge/sources.json`;
- use official sources for current Codex product behavior;
- keep fetched external content in `.wiki-cache/` unless redistribution is
  allowed;
- distinguish verified guidance, community practice, experiments, and
  inference;
- update `knowledge/index.md` and `knowledge/log.md`;
- pass `wiki_lint.py`; and
- use a pull request for factual changes.

Keep wiki pages as compact evidence maps. Do not duplicate a complete module,
skill, or external article.

## Pull request checklist

- [ ] Product claims are linked to official documentation.
- [ ] Examples are safe to copy into a test repository.
- [ ] New links are relative where possible.
- [ ] `python3 scripts/validate_repo.py` passes.
- [ ] Playground and measurement tests pass.
- [ ] Living-wiki changes pass `wiki_lint.py`.
- [ ] Changed skills pass `quick_validate.py`.
- [ ] The change is described in plain language.
- [ ] The final diff contains no generated caches or unrelated edits.

## Style

- Use short paragraphs and descriptive headings.
- Explain why a workflow exists before showing configuration.
- Separate stable principles from version-sensitive commands.
- Use “Codex can” only when supported by official documentation.
- Avoid unverified productivity multipliers.

By contributing, you agree that your contribution is licensed under this
repository's [MIT License](LICENSE).
