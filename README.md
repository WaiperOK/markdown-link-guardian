# markdown-local-link-checker

Check Markdown files for broken local (relative) links.

## Install (dev)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Usage

```bash
markdown-local-link-checker --help
```

## Tests

```bash
python -m unittest discover -s tests
```
