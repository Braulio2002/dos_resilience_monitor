"""Tests unitarios para HardeningChecklistService."""

from app.application.services.hardening_checklist_service import HardeningChecklistService


class TestHardeningChecklistService:
    def setup_method(self):
        self.service = HardeningChecklistService()

    def test_generate_checklist(self):
        raw = {
            "linux": [
                {"control": "syncookies", "expected_value": "1", "description": "SYN Cookies", "area": "Linux"}
            ]
        }
        items = self.service.generate(raw)
        assert len(items) == 1
        assert items[0].control == "syncookies"
        assert items[0].status == "PENDIENTE"

    def test_checklist_evaluates_when_current_value_present(self):
        raw = {
            "linux": [
                {
                    "control": "syncookies",
                    "expected_value": "1",
                    "current_value": "1",
                    "description": "SYN Cookies",
                    "area": "Linux",
                }
            ]
        }
        items = self.service.generate(raw)
        assert items[0].status == "CUMPLE"

    def test_checklist_fails_when_mismatch(self):
        raw = {
            "linux": [
                {
                    "control": "syncookies",
                    "expected_value": "1",
                    "current_value": "0",
                    "description": "SYN Cookies",
                    "area": "Linux",
                }
            ]
        }
        items = self.service.generate(raw)
        assert items[0].status == "NO_CUMPLE"
