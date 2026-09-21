from fastapi import APIRouter

router = APIRouter(prefix="/api/notifications", tags=["notifications"])


@router.get("")
def notifications():
    return [{"id": "notif-1", "title": "Backend online", "body": "Live research services are available.", "read": False}]


@router.post("/{notification_id}/read")
def mark_read(notification_id: str):
    return {"id": notification_id, "read": True}
