from fastapi import FastAPI

app = FastAPI(
    title="Student Job Tracker API",
    description="Backend API for tracking student job applications",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Student Job Tracker API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }



