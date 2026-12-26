import sys
from types import ModuleType

from ovos_workshop.decorators import fallback_handler
if isinstance(fallback_handler, ModuleType):  # reload: the package name is this module
    fallback_handler = fallback_handler.__wrapped__


class _CallableModule(ModuleType):
    """Importing this submodule rebinds `ovos_workshop.decorators.fallback_handler`
    to the module. Calling the module keeps that name usable as the decorator."""

    def __call__(self, *args, **kwargs):
        return self.__wrapped__(*args, **kwargs)


sys.modules[__name__].__wrapped__ = fallback_handler
sys.modules[__name__].__class__ = _CallableModule
