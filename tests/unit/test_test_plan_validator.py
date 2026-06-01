"""Tests unitarios para TestPlanValidatorService."""

import pytest

from app.application.services.test_plan_validator_service import TestPlanValidatorService
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.exceptions.domain_exceptions import LimitExceededError, ValidationError


class TestTestPlanValidatorService:
    def setup_method(self):
        self.service = TestPlanValidatorService()
        self.target = Target(
            name="API QA",
            base_url="https://qa.example.com",
            authorized=True,
            max_vus=100,
            max_duration_minutes=10,
        )

    def test_valid_plan_passes(self):
        plan = TestPlan(
            tool="k6",
            mode="dry-run",
            target_name="API QA",
            vus=50,
            duration="5m",
            method="GET",
        )
        # No debe lanzar excepcion
        self.service.validate(plan, self.target)

    def test_vus_exceeded_raises(self):
        plan = TestPlan(
            tool="k6",
            target_name="API QA",
            vus=200,
            duration="5m",
            method="GET",
        )
        with pytest.raises(LimitExceededError, match="Concurrencia"):
            self.service.validate(plan, self.target)

    def test_duration_exceeded_raises(self):
        plan = TestPlan(
            tool="k6",
            target_name="API QA",
            vus=10,
            duration="20m",
            method="GET",
        )
        with pytest.raises(LimitExceededError, match="Duracion"):
            self.service.validate(plan, self.target)

    def test_write_method_blocked_by_default(self):
        plan = TestPlan(
            tool="k6",
            target_name="API QA",
            vus=10,
            duration="1m",
            method="POST",
            allow_write_methods=False,
        )
        with pytest.raises(ValidationError, match="bloqueado por defecto"):
            self.service.validate(plan, self.target)

    def test_write_method_allowed_when_explicit(self):
        plan = TestPlan(
            tool="k6",
            target_name="API QA",
            vus=10,
            duration="1m",
            method="POST",
            allow_write_methods=True,
        )
        self.service.validate(plan, self.target)

    def test_unsupported_tool_raises(self):
        plan = TestPlan(
            tool="hping3",
            target_name="API QA",
            vus=10,
            duration="1m",
            method="GET",
        )
        with pytest.raises(ValidationError, match="no esta soportada"):
            self.service.validate(plan, self.target)
