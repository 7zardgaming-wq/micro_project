from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import models, auth
from ..database import get_db

router = APIRouter(prefix="/badges", tags=["Badges"])


@router.get("/")
def get_badges(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    badges = db.query(models.Badge).filter(models.Badge.user_id == current_user.id).all()
    return [{"badge_name": b.badge_name, "earned_at": b.earned_at} for b in badges]


def award_badge(db: Session, user_id: int, badge_name: str) -> models.Badge:
    """Call this from trade_service or elsewhere once achievement logic is defined,
    e.g. award_badge(db, user.id, 'First Trade') after a user's first buy."""
    existing = (
        db.query(models.Badge)
        .filter(models.Badge.user_id == user_id, models.Badge.badge_name == badge_name)
        .first()
    )
    if existing:
        return existing

    badge = models.Badge(user_id=user_id, badge_name=badge_name)
    db.add(badge)
    db.commit()
    db.refresh(badge)
    return badge
