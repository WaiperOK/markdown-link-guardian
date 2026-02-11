# markdown-link-guardian

Local Markdown link integrity checker.

## Overview

Detect broken local links in Markdown trees before docs are published.

## Why This Exists

Prevent broken docs navigation in repositories, handbooks, and knowledge bases.

## Features

- Directory-wide Markdown discovery
- Relative link resolution against file location
- Skips external links and local hash-only anchors
- Non-zero exit code when broken links are detected

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Quick Start

```bash
markdown-link-guardian docs/
markdown-link-guardian README.md
```

## Development

```bash
python -m pip install -U pip
python -m pip install -e . ruff build
ruff check src tests
PYTHONPATH=src python -m unittest discover -s tests
python -m build
```

## CI

This repository uses GitHub Actions for linting, test execution, and package build validation on every push and pull request.

## Security Notes

- Treat this repository as a developer utility, not a hosted auth platform.
- Review outputs before making security decisions in production environments.
