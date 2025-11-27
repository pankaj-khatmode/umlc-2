from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from models import ExecutionRequest, ExecutionResult
from executor import ExecutionService
from ai_service import AIService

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
ai_service = AIService()

# Pydantic model for AI requests
class AIRequest(BaseModel):
    code: str
    language: str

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

@app.post("/ai/explain")
async def explain_code(request: AIRequest):
    """Explain what the code does."""
    explanation = ai_service.explain_code(request.code, request.language)
    return {"explanation": explanation}

@app.post("/ai/optimize")
async def optimize_code(request: AIRequest):
    """Suggest code optimizations."""
    optimization = ai_service.optimize_code(request.code, request.language)
    return {"optimization": optimization}

@app.post("/ai/fix-bugs")
async def find_bugs(request: AIRequest):
    """Find and fix bugs in the code."""
    bugs = ai_service.find_bugs(request.code, request.language)
    return {"bugs": bugs}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
