from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "Student Job Tracker API is running"
    }



