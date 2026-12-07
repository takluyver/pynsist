# Contributing to Pynsist

Thank you for wanting to improve Pynsist! This guide will help you get started.

## How to contribute

1. **Fork the repository** on GitHub.
2. **Clone your fork** locally:

   ```bash
   git clone https://github.com/TU-USUARIO/pynsist.git
   cd pynsist
   ```

3. **Create a branch** for your change:

   ```bash
   git checkout -b feature/your-change-name
   ```

4. **Make your changes** and test them:

   ```bash
   # On Linux/macOS
   python -m pytest nsist/tests

   # On Windows (recommended for Windows-specific changes)
   pytest -v nsist/tests
   ```

5. **Commit your changes** with a clear message:

   ```bash
   git add .
   git commit -m "Describe what you changed and why"
   ```

6. **Push to your fork**:

   ```bash
   git push origin feature/your-change-name
   ```

7. **Open a Pull Request** on the original repository.

## Areas where help is needed

- **Windows CI:** Pynsist builds Windows installers, but most tests run on Linux. Help is needed to add and maintain Windows test jobs.
- **Documentation:** Examples, docstrings, and the config file reference can always be improved.
- **Modern packaging:** Support for `pyproject.toml` configuration alongside the INI config file.
- **Testing:** More tests for Windows-specific code paths (registry access, `makensis` detection, bitness selection).

## Code style

- Follow PEP 8.
- Run `ruff check nsist tests` before submitting.
- Run `mypy nsist` for type checking.
- Keep changes focused: one feature or bugfix per Pull Request.

## Reporting issues

When opening an issue, please include:

- Your operating system and Python version.
- The Pynsist version (`pynsist --version`).
- Your `installer.cfg` (if relevant).
- The full error message or traceback.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
