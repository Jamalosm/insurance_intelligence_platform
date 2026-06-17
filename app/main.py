from fastapi import FastAPI

app = FastAPI(
    title="Insurance Claim Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "message": "ICIP Backend Running"
    }