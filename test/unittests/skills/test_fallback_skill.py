import time
from unittest import TestCase
from unittest.mock import patch, Mock

from threading import Event
from ovos_utils.fakebus import FakeBus
from ovos_bus_client.message import Message
from ovos_workshop.decorators import fallback_handler
from ovos_workshop.skills.fallback import   FallbackSkill


class V2FallbackSkill(FallbackSkill):
    def __init__(self):
        super().__init__(FakeBus(), "fallback_v2")

    def can_answer(self, message):
        return True

    @fallback_handler
    def handle_fallback(self, message):
        pass

    @fallback_handler(10)
    def high_prio_fallback(self, message):
        pass



class _ConcreteFallback(FallbackSkill):
    """FallbackSkill is abstract, so tests need a class that satisfies the
    can_answer contract the same way a real skill does."""

    def can_answer(self, message):
        return False


class TestFallbackSkillV2(TestCase):
    fallback_skill = _ConcreteFallback(FakeBus(), "test_fallback_v2")

    def test_class_inheritance(self):
        from ovos_workshop.skills.ovos import OVOSSkill
        self.assertIsInstance(self.fallback_skill, OVOSSkill)
        self.assertIsInstance(self.fallback_skill, FallbackSkill)

    def test_00_init(self):
        from ovos_workshop.skills.ovos import OVOSSkill
        self.assertIsInstance(self.fallback_skill, FallbackSkill)
        self.assertIsInstance(self.fallback_skill, OVOSSkill)

    def test_priority(self):
        FallbackSkill.fallback_config = {}

        # No config or handlers
        self.assertEqual(self.fallback_skill.priority, 101)
        # Config override
        FallbackSkill.fallback_config = \
            {"fallback_priorities": {"test_fallback_v2": 10}}
        self.assertEqual(self.fallback_skill.priority, 10,
                         self.fallback_skill.fallback_config)

        fallback_skill = V2FallbackSkill()

        # Minimum handler
        self.assertEqual(fallback_skill.priority, 10)
        # Config override
        FallbackSkill.fallback_config['fallback_priorities'][
            fallback_skill.skill_id] = 80
        self.assertEqual(fallback_skill.priority, 80)

        FallbackSkill.fallback_config = {}

    def test_can_answer(self):
        self.assertFalse(self.fallback_skill.can_answer(Message("")))

    def test_register_system_event_handlers(self):
        self.assertTrue(any(["ovos.skills.fallback.ping" in tup
                             for tup in self.fallback_skill.events]))
        self.assertTrue(any([f"ovos.skills.fallback.{self.fallback_skill.skill_id}.request"
                             in tup for tup in self.fallback_skill.events]))

    def test_handle_fallback_ack(self):
        def mock_pong(message: Message):
            self.assertEqual(message.data["skill_id"],
                             self.fallback_skill.skill_id)
            self.assertEqual(message.context["skill_id"],
                             self.fallback_skill.skill_id)
            self.assertEqual(message.data["can_handle"], "test")
        
        orig_can_answer = self.fallback_skill.can_answer
        self.fallback_skill.can_answer = Mock(return_value="test")
        self.fallback_skill.bus.once("ovos.skills.fallback.pong", mock_pong)

        self.fallback_skill._handle_fallback_ack(Message("test"))
        self.fallback_skill.can_answer = orig_can_answer
        

    def test_handle_fallback_request(self):
        start_event = Event()
        handler_event = Event()

        def mock_start(message: Message):
            start_event.set()
        
        def mock_handler(message: Message):
            handler_event.set()
            return True
        
        def mock_resonse(message: Message):
            self.assertTrue(message.data["result"])
            self.assertEqual(message.data["fallback_handler"],
                             "mock_handler")
        
        self.fallback_skill.bus.once(
            f"ovos.skills.fallback.{self.fallback_skill.skill_id}.start",
            mock_start
        )
        self.fallback_skill.bus.once(
            f"ovos.skills.fallback.{self.fallback_skill.skill_id}.response",
            mock_resonse
        )
        self.fallback_skill._fallback_handler = mock_handler

        self.fallback_skill._handle_fallback_request(Message("test"))
        time.sleep(0.2)  # above runs in a killable thread

        self.assertTrue(start_event.is_set())
        self.assertTrue(handler_event.is_set())

        self.fallback_skill._fallback_handler = None

    def test_register_fallback(self):
        priority = 75

        def fallback_service_register(message: Message):
            self.assertEqual(message.data["skill_id"],
                             self.fallback_skill.skill_id)
            self.assertEqual(message.data["priority"], priority)
        
        # test with f"ovos.skills.fallback.{self.skill_id}"
        def mock_handler(_: Message):
            return True
            
        self.fallback_skill.bus.once(
            f"ovos.skills.fallback.register", fallback_service_register
        )
        self.fallback_skill.register_fallback(mock_handler, priority)
        self.assertIs(self.fallback_skill._fallback_handler, mock_handler)
        self.assertEqual(self.fallback_skill.priority, priority)

        self.fallback_skill.remove_fallback()

    def test_second_fallback_handler_is_refused(self):
        registrations = []
        self.fallback_skill.bus.on("ovos.skills.fallback.register",
                                   registrations.append)

        def first(_: Message):
            return True

        def second(_: Message):
            return True

        from ovos_workshop.skills.fallback import LOG as fallback_log
        try:
            self.fallback_skill.register_fallback(first, 75)
            with patch.object(fallback_log, "error") as mock_error:
                self.fallback_skill.register_fallback(second, 10)
            self.assertIs(self.fallback_skill._fallback_handler, first)
            self.assertEqual(self.fallback_skill.priority, 75)
            self.assertEqual(len(registrations), 1)
            logged = mock_error.call_args[0][0]
            self.assertIn("'first'", logged)
            self.assertIn("'second'", logged)
            self.assertIn(self.fallback_skill.skill_id, logged)
        finally:
            self.fallback_skill.bus.remove("ovos.skills.fallback.register",
                                           registrations.append)
            self.fallback_skill.remove_fallback()
    
    def test_two_decorated_handlers_register_the_lowest_priority(self):
        class TwoHandlers(_ConcreteFallback):
            @fallback_handler(priority=80)
            def a_late(self, message):
                return True

            @fallback_handler(priority=20)
            def b_early(self, message):
                return True

        from ovos_workshop.skills.fallback import LOG as fallback_log
        # discovery returns a set; fix the order that would keep the wrong handler
        with patch("ovos_workshop.skills.fallback.get_non_properties",
                   return_value=["a_late", "b_early"]), \
                patch.object(fallback_log, "error") as mock_error:
            skill = TwoHandlers(bus=FakeBus(), skill_id="two.handlers")
        try:
            self.assertEqual(skill._fallback_handler.__name__, "b_early")
            self.assertEqual(skill.priority, 20)
            logged = [c[0][0] for c in mock_error.call_args_list
                      if "one fallback handler" in c[0][0]]
            self.assertEqual(len(logged), 1)
            self.assertIn("ignoring 'TwoHandlers.a_late'", logged[0])
            self.assertIn("handler 'TwoHandlers.b_early'", logged[0])
        finally:
            skill.default_shutdown()

    def test_remove_fallback(self):

        def mock_handler(_: Message):
            return True
        
        def fallback_service_deregister(message: Message):
            deregister_event.set()
            self.assertEqual(message.data["skill_id"],
                             self.fallback_skill.skill_id)
        
        deregister_event = Event()
        self.fallback_skill.bus.once(
            f"ovos.skills.fallback.deregister", fallback_service_deregister
        )
        self.fallback_skill._fallback_handler = mock_handler
        self.assertFalse(self.fallback_skill.remove_fallback(print))
        self.assertIs(self.fallback_skill._fallback_handler, mock_handler)
        self.assertTrue(self.fallback_skill.remove_fallback(mock_handler))
        self.assertIsNone(self.fallback_skill._fallback_handler)
        self.assertTrue(deregister_event.is_set())
        deregister_event.clear()
        self.assertFalse(deregister_event.is_set())

        self.fallback_skill.bus.once(
            f"ovos.skills.fallback.deregister", fallback_service_deregister
        )
        self.fallback_skill._fallback_handler = mock_handler
        self.assertTrue(self.fallback_skill.remove_fallback())
        self.assertIsNone(self.fallback_skill._fallback_handler)
        self.assertTrue(deregister_event.is_set())

    def test_default_shutdown(self):
        # TODO
        pass

    def test_default_shutdown_on_uninitialized_skill_logs_no_error(self):
        """
        A FallbackSkill built without `bus`/`skill_id` kwargs never runs
        `_startup`, so `_bus` stays unset. `FallbackSkill.default_shutdown`
        must not touch the `bus` property for that case: it raises after
        logging a full stack trace at ERROR level.
        """
        from ovos_workshop.skills.fallback import LOG as fallback_log

        test_skill = _ConcreteFallback()  # no bus, no skill_id

        with patch.object(fallback_log, "error") as mock_error:
            test_skill.default_shutdown()

        mock_error.assert_not_called()

    def test_register_decorated(self):
        # TODO
        pass

    def test_handle_fallback_request_never_emits_utterance_handled(self):
        # PIPELINE-1 §9.5: the core emits `ovos.utterance.handled` for a
        # fallback match itself; the skill must not also emit it.
        from ovos_spec_tools import SpecMessage
        msg = Message("test", {}, {"utterance_id": "uid-fb"})

        captured = []
        self.fallback_skill.bus.on(SpecMessage.UTTERANCE_HANDLED.value,
                                   lambda m: captured.append(m))
        self.fallback_skill._fallback_handler = lambda message: True
        self.fallback_skill._handle_fallback_request(msg)
        time.sleep(0.2)  # runs in a killable thread

        self.assertEqual(captured, [])
        self.fallback_skill._fallback_handler = None


class TestFallbackIsAbstract(TestCase):
    """can_answer is declared abstract, but FallbackSkill used the default
    metaclass, so the declaration was inert: a skill without can_answer loaded
    fine and then raised NotImplementedError inside the ping handler, which is
    registered with speak_errors=False. The skill silently never answered."""

    def test_a_skill_without_can_answer_cannot_be_created(self):
        class Incomplete(FallbackSkill):
            @fallback_handler
            def handle_fallback(self, message):
                pass

        with self.assertRaises(TypeError):
            Incomplete(FakeBus(), "incomplete.test")

    def test_a_skill_with_can_answer_is_created(self):
        class Complete(FallbackSkill):
            def can_answer(self, message):
                return True

        skill = Complete(FakeBus(), "complete.test")
        self.assertTrue(skill.can_answer(Message("")))
