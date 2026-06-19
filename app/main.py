from fastapi import FastAPI
from seeders.role_seeder import seed_roles
from db.session import SessionLocal
from api.v1.auth import router as auth_router

app = FastAPI(
    title="Insurance Claim Intelligence Platform",
    version="1.0.0"
)


app.include_router(auth_router)




@app.get("/")
def health_check():
    return {
        "message": "ICIP Backend Running"
    }

@app.on_event("startup")
def startup():

    db = SessionLocal()

    try:
        seed_roles(db)

    finally:
        db.close()
