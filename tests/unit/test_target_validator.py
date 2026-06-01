"""Tests unitarios para TargetValidatorService."""

import pytest

from app.application.services.target_validator_service import TargetValidatorService
from app.domain.entities.target import Target
from app.domain.exceptions.domain_exceptions import UnauthorizedTargetError, ValidationError


class TestTargetValidatorService:
    def test_validate_existing_authorized_target(self):
        targets = [
            Target(
                name="API QA",
                base_url="https://qa.example.com",
                authorized=True,
                max_vus=100,
                max_duration_minutes=10,
            )
        ]
        service = TargetValidatorService(targets)
        result = service.validate("API QA")
        assert result.name == "API QA"
        assert result.is_authorized() is True

    def test_validate_non_existing_target_raises(self):
        targets = [Target(name="API QA", base_url="https://qa.example.com", authorized=True)]
        service = TargetValidatorService(targets)
        with pytest.raises(ValidationError, match="no existe"):
            service.validate("Inexistente")

    def test_validate_unauthorized_target_raises(self):
        targets = [
            Target(
                name="API Prod",
                base_url="https://api.example.com",
                authorized=False,
                max_vus=0,
                max_duration_minutes=0,
            )
        ]
        service = TargetValidatorService(targets)
        with pytest.raises(UnauthorizedTargetError, match="no esta autorizado"):
            service.validate("API Prod")

    def test_validate_invalid_url_raises(self):
        # Pydantic HttpUrl ya rechaza esquemas no HTTP/HTTPS en la capa de dominio
        from pydantic import ValidationError as PydanticValidationError

        with pytest.raises(PydanticValidationError, match="url_scheme"):
            Target(
                name="API FTP",
                base_url="ftp://ftp.example.com",
                authorized=True,
                max_vus=10,
                max_duration_minutes=5,
            )
