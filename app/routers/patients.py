from fastapi import APIRouter

router = APIRouter(prefix="/patients", tags=["Patients"])

@router.get("/")
def list_patients() -> dict[str, str]:
    return {"message" : "Patients endpoint is wired and ready"}