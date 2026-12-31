"""Tests for the discovery entries of the metrics."""

from unittest import TestCase

from linux2mqtt.metrics import VirtualMemoryMetrics


class TestStateClass(TestCase):
    """All sensors need a state class for long-term statistics."""

    def test_state_class(self) -> None:
        """Every entity is a measurement."""
        for disable_attributes in (True, False):
            entries = VirtualMemoryMetrics().get_discovery_for_homeassistant(
                "{}/state",
                "status",
                "{}/availability",
                {"identifiers": "host", "name": "host", "model": "Linux"},
                disable_attributes,
            )
            self.assertEqual({e["state_class"] for e in entries}, {"measurement"})
