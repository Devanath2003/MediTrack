from fastapi import APIRouter

router = APIRouter(prefix="/doctors",tags=["Doctors"])

@router.get("/")
def list_doctors() -> dict[str, str]:
    return {"message" : "Doctors endpoint is wired and ready"}

