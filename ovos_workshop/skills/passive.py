import warnings

from ovos_utils.log import log_deprecation

from ovos_workshop.skills.active import ActiveSkill
from ovos_workshop.version import VERSION_MAJOR

_PASSIVE_REMOVAL_VERSION = f"{VERSION_MAJOR + 1}.0.0"


class PassiveSkill(ActiveSkill):
    """Deprecated. Observe utterances with an utterance transformer plugin (OVOS-TRANSFORM-1)."""

    def __init__(self, *args, **kwargs):
        msg = (f"{type(self).__module__}.{type(self).__qualname__}: "
               "PassiveSkill is deprecated: a skill cannot observe an utterance "
               "through converse. Use an utterance transformer plugin (OVOS-TRANSFORM-1).")
        log_deprecation(msg, _PASSIVE_REMOVAL_VERSION)
        warnings.warn(msg, DeprecationWarning, stacklevel=2)
        super().__init__(*args, **kwargs)

    def handle_utterance(self, utterances, lang="en-us"):
        """ Listen to all utterances passively, eg, take metrics """

    def converse(self, utterances, lang="en-us"):
        self.handle_utterance(utterances, lang)
        return False
