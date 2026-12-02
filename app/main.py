from fastapi import FastAPI

from app.routers import patients, doctors

app = FastAPI(
    title="MediTrack API",
    description="Clinic, doctor, and appointment management backend",
    version="0.1.0",
)

app.include_router(patients.router)
app.include_router(doctors.router)

@app.get("/health", tags=["System"])
def health_check() -> dict[str,str]:
    return {"status": "healthy"}