# Pynsist

Pynsist is a tool to build Windows installers for Python applications. The
installers bundle Python itself, so you can distribute your application to
people who don't have Python installed.

## Repository structure

```
pynsist/
├── nsist/              # Core package: builder, config reader, NSIS writer, wheel handling
├── nsist/tests/        # pytest tests
├── doc/                # Sphinx documentation (reStructuredText)
├── examples/           # Example installer configs for various GUI frameworks
├── .github/workflows/  # GitHub Actions CI (Linux + Windows)
└── pyproject.toml      # Project metadata and dependencies
```

## Key files

- `nsist/__init__.py` — `InstallerBuilder` class and `main()` entry point.
- `nsist/configreader.py` — INI config file parsing and validation.
- `nsist/nsiswriter.py` — Generates the `.nsi` script for NSIS.
- `nsist/wheels.py` — Downloads and prepares PyPI wheels.
- `nsist/commands.py` — Prepares command-line wrappers for installed commands.
- `nsist/copymodules.py` — Copies installed Python packages into the build.

## How to run tests

```bash
# Linux/macOS
python -m pytest nsist/tests

# Windows (recommended for Windows-specific code paths)
pytest -v nsist/tests
```

## How to build an installer (quick test)

1. Install NSIS (`choco install nsis` on Windows, or from nsis.sourceforge.net).
2. Copy an example config: `cp examples/console/installer.cfg test.cfg`
3. Run: `python -m nsist test.cfg`
4. Check `build/nsist/` for the generated `.exe` installer.

## Notes for AI agents

- Pynsist runs on Linux but produces Windows installers. Some code paths are Windows-only (`os.name == 'nt'`).
- The default embedded Python version is in `nsist/__init__.py` as `DEFAULT_PY_VERSION`.
- Tests use `pytest`; network-dependent tests are marked with `network`.
- When changing config file handling, update both `configreader.py` and `doc/cfgfile.rst`.
