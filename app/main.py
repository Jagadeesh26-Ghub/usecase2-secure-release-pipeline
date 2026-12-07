
import os

from fastapi import FastAPI, Header, HTTPException

app = FastAPI(
    title="Secure Release Pipeline API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Secure Release Pipeline API",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/protected")
def protected_endpoint(
    x_api_key: str | None = Header(default=None)
):
    expected_key = os.getenv("APP_API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=503,
            detail="API key is not configured"
        )

    if x_api_key != expected_key:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    return {"message": "Authentication successful"}
