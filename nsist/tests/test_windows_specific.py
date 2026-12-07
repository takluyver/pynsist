"""Tests for Windows-specific code paths in Pynsist.

These tests run on all platforms by mocking the Windows registry and
platform-specific behavior, ensuring Windows logic is exercised even
when CI runs on Linux.
"""

import sys
from pathlib import Path
from unittest import mock

import pytest


@pytest.fixture
def mock_windows_platform():
    """Mock the environment as Windows so Windows-specific code paths run."""
    with mock.patch('os.name', 'nt'), \
         mock.patch('sys.platform', 'win32'), \
         mock.patch('sys.maxsize', 2**63 - 1):
        yield


def test_find_makensis_win_found(mock_windows_platform):
    """makensis.exe path is found from registry on Windows."""
    from nsist import find_makensis_win

    fake_registry_value = r'C:\Program Files (x86)\NSIS'
    with mock.patch('winreg.QueryValue', return_value=fake_registry_value), \
         mock.patch('os.path.join', side_effect=lambda *a: '\\'.join(a)):
        result = find_makensis_win()
        assert result.endswith('makensis.exe')


def test_find_makensis_win_not_found(mock_windows_platform):
    """Returns None when NSIS is not registered in the Windows registry."""
    from nsist import find_makensis_win

    with mock.patch('winreg.QueryValue', side_effect=OSError()):
        assert find_makensis_win() is None


def test_default_bitness_64_on_windows(mock_windows_platform):
    """On 64-bit Windows, default bitness is 64."""
    # Re-import module to re-evaluate DEFAULT_BITNESS with mocked platform
    import importlib
    import nsist
    importlib.reload(nsist)
    assert nsist.DEFAULT_BITNESS == 64


def test_default_bitness_32_on_windows_32bit(mock_windows_platform):
    """On 32-bit Windows, default bitness is 32."""
    import importlib
    import nsist

    with mock.patch('nsist.sys.maxsize', 2**31 - 1):
        importlib.reload(nsist)
        assert nsist.DEFAULT_BITNESS == 32


def test_python_version_validation_accepts_3_11(mock_windows_platform):
    """Python 3.11.x versions pass validation."""
    from nsist import InstallerBuilder
    from pathlib import Path

    builder = InstallerBuilder(
        appname='TestApp',
        version='1.0',
        shortcuts={},
        py_version='3.11.9',
        py_bitness=64,
        build_dir=str(Path('/tmp/test_build')),
    )
    assert builder.py_version == '3.11.9'


def test_python_version_validation_rejects_old_version(mock_windows_platform):
    """Python versions below 3.5 raise InputError."""
    import pytest
    from nsist import InstallerBuilder, InputError
    from pathlib import Path

    with pytest.raises(InputError):
        InstallerBuilder(
            appname='TestApp',
            version='1.0',
            shortcuts={},
            py_version='3.4.0',
            py_bitness=64,
            build_dir=str(Path('/tmp/test_build')),
        )


def test_python_download_url_64bit(mock_windows_platform):
    """64-bit Python download URL uses amd64 architecture."""
    from nsist import InstallerBuilder
    from pathlib import Path

    builder = InstallerBuilder(
        appname='TestApp',
        version='1.0',
        shortcuts={},
        py_version='3.11.9',
        py_bitness=64,
        build_dir=str(Path('/tmp/test_build')),
    )
    url, filename = builder._python_download_url_filename()
    assert 'amd64' in url
    assert 'python-3.11.9-embed-amd64.zip' == filename


def test_python_download_url_32bit(mock_windows_platform):
    """32-bit Python download URL uses win32 architecture."""
    from nsist import InstallerBuilder
    from pathlib import Path

    builder = InstallerBuilder(
        appname='TestApp',
        version='1.0',
        shortcuts={},
        py_version='3.11.9',
        py_bitness=32,
        build_dir=str(Path('/tmp/test_build')),
    )
    url, filename = builder._python_download_url_filename()
    assert 'win32' in url
    assert 'python-3.11.9-embed-win32.zip' == filename
