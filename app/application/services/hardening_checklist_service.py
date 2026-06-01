"""Servicio de checklist defensivo."""


from app.domain.entities.resilience_report import ChecklistItem
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class HardeningChecklistService:
    """Genera y evalua el checklist de hardening defensivo."""

    def generate(self, raw_checklist: dict) -> list[ChecklistItem]:
        """Convierte el checklist crudo en items estructurados.

        Args:
            raw_checklist: Diccionario con el checklist (de hardening_checklist.json).

        Returns:
            Lista de ChecklistItem.
        """
        logger.info("Generando checklist de hardening")
        items: list[ChecklistItem] = []

        for area, controls in raw_checklist.items():
            if not isinstance(controls, list):
                continue
            for ctrl in controls:
                item = ChecklistItem(
                    area=ctrl.get("area", area),
                    control=ctrl.get("control", "unknown"),
                    expected_value=str(ctrl.get("expected_value", "")),
                    current_value=str(ctrl.get("current_value", "")),
                    status="PENDIENTE",
                    recommendation=ctrl.get("description", ""),
                )
                # Evaluacion basica si hay current_value
                if item.current_value and item.expected_value:
                    if item.current_value.lower() == item.expected_value.lower():
                        item.status = "CUMPLE"
                    else:
                        item.status = "NO_CUMPLE"
                items.append(item)

        logger.info("Checklist generado con %d items", len(items))
        return items
