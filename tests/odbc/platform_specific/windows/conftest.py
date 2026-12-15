import platform

import pytest

if platform.system() != "Windows":
    pytest.skip("These tests only run on Windows.", allow_module_level=True)
