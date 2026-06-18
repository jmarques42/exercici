from sqlalchemy.orm import Session
from dependencies.models.audit_log import AuditLog


def log(db: Session, entity: str, entity_id: int, action: str, detail: str = "") -> None:
    entry = AuditLog(entity=entity, entity_id=entity_id, action=action, detail=detail)
    db.add(entry)
