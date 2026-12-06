"""`fallback_handler` is both a decorator in `ovos_workshop.decorators` and a
legacy submodule. Each import order must leave the decorator usable."""
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

USE = """
def f(): pass
assert callable(fallback_handler)
assert fallback_handler(priority=3)(f).fallback_priority == 3
def g(): pass
assert fallback_handler()(g).fallback_priority == 50
"""


def run(code: str):
    return subprocess.run([sys.executable, "-c", code + USE],
                          env={**os.environ, "PYTHONPATH": ROOT},
                          capture_output=True, text=True)


class TestFallbackHandlerImportOrder(unittest.TestCase):
    def check(self, code: str):
        result = run(code)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_package_then_submodule_then_package_name(self):
        self.check("import ovos_workshop.decorators\n"
                   "import ovos_workshop.decorators.fallback_handler\n"
                   "from ovos_workshop.decorators import fallback_handler\n")

    def test_submodule_then_package_name(self):
        self.check("import ovos_workshop.decorators.fallback_handler\n"
                   "from ovos_workshop.decorators import fallback_handler\n")

    def test_function_from_submodule(self):
        self.check("from ovos_workshop.decorators.fallback_handler "
                   "import fallback_handler\n"
                   "import types\n"
                   "assert isinstance(fallback_handler, types.FunctionType)\n")

    def test_module_alias_attribute(self):
        self.check("import ovos_workshop.decorators.fallback_handler as m\n"
                   "fallback_handler = m.fallback_handler\n")

    def test_reload_then_function_from_submodule(self):
        self.check("import importlib\n"
                   "import ovos_workshop.decorators.fallback_handler as m\n"
                   "importlib.reload(m)\n"
                   "from ovos_workshop.decorators.fallback_handler "
                   "import fallback_handler\n")

    def test_double_reload(self):
        self.check("import importlib\n"
                   "import ovos_workshop.decorators.fallback_handler as m\n"
                   "importlib.reload(m)\nimportlib.reload(m)\n"
                   "from ovos_workshop.decorators.fallback_handler "
                   "import fallback_handler\n")

    def test_reload_then_package_name(self):
        self.check("import importlib\n"
                   "import ovos_workshop.decorators.fallback_handler as m\n"
                   "importlib.reload(m)\n"
                   "from ovos_workshop.decorators import fallback_handler\n")

    def test_signature_shows_priority(self):
        self.check("import inspect\n"
                   "import ovos_workshop.decorators.fallback_handler\n"
                   "from ovos_workshop.decorators import fallback_handler\n"
                   "assert 'priority' in inspect.signature("
                   "fallback_handler).parameters\n")


if __name__ == "__main__":
    unittest.main()
