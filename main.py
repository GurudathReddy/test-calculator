from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os

app = FastAPI()

# Mount static files for the calculator UI
app.mount("/static", StaticFiles(directory="static"), name="static")

class CalcRequest(BaseModel):
    expression: str

def safe_eval(expr: str):
    # Only allow numbers and math operators
    allowed = set("0123456789+-*/(). ")
    if not set(expr) <= allowed:
        raise ValueError("Invalid characters in expression.")
    try:
        # Evaluate the expression safely
        result = eval(expr, {"__builtins__": None}, {})
        return result
    except Exception:
        raise ValueError("Invalid expression.")

@app.post("/api/calc")
async def calculate(calc_req: CalcRequest):
    try:
        result = safe_eval(calc_req.expression)
        return {"result": result}
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

@app.get("/")
async def root():
    # Serve the main calculator UI
    index_path = os.path.join("static", "index.html")
    return FileResponse(index_path)
