import platform

import pytest

if platform.system() != "Linux":
    pytest.skip("These tests only run on Linux.", allow_module_level=True)
