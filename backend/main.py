from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import ExecutionRequest, ExecutionResult
from executor import ExecutionService

app = FastAPI(title="Universal Compiler API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

executor = ExecutionService(timeout=5)

@app.post("/execute", response_model=ExecutionResult)
async def execute_code(request: ExecutionRequest):
    result = executor.execute(request.language, request.code, request.input_data)
    return result

@app.get("/languages")
async def get_languages():
    return {
        "languages": [
            {"id": "python", "name": "Python (3.x)"},
            {"id": "java", "name": "Java (OpenJDK)"},
            {"id": "javascript", "name": "JavaScript (Node.js)"},
            {"id": "c", "name": "C (GCC)"},
            {"id": "cpp", "name": "C++ (G++)"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
