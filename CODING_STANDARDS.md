# Coding standards

The judgement rules a review enforces. The mechanical rules are checked by the hooks in `.pre-commit-config.yaml` and by CI: ruff (PEP 8, naming, Google docstrings), ruff format, strict pyright, `scripts/check_source.py` (no comments, ASCII-only sources) and `uv lock --check`.

## Design

- An interface is an abstract base class (`abc.ABC` with `@abstractmethod`s); an implementation inherits its base explicitly and marks its methods `@override`.
- A private helper serving one class is a private method of that class; a helper shared by several classes stays a module-level private function.
- Use the terms of `GLOSSARY.md` in names and docstrings.

## Docstrings

- One line, stating what the name and signature cannot; no Args, Returns or Raises sections. Module docstrings included.

## Typing

- Typing gaps in matplotlib are handled in the pyright configuration, never inline.

## Checks

- When a check seems to need a comment, a `# noqa` or a `# type: ignore`, stop and ask.
