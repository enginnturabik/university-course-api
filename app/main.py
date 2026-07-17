from fastapi import FastAPI


app = FastAPI(
    title="University Course Enrollment API",
    description="Backend API for managing university course enrollment.",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "healthy"}