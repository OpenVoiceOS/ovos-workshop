import sys
from types import ModuleType

from ovos_workshop.decorators import fallback_handler


class _CallableModule(ModuleType):
    """Importing this submodule rebinds `ovos_workshop.decorators.fallback_handler`
    to the module. Calling the module keeps that name usable as the decorator."""

    def __call__(self, *args, **kwargs):
        return fallback_handler(*args, **kwargs)


sys.modules[__name__].__class__ = _CallableModule
