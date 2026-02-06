import json
from enum import Enum
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Use absolute path for data.json to ensure it works in any environment (like PythonAnywhere)
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

class Tool(BaseModel):
    name: str
    description: str
    url: str
    category: str

def load_data() -> List[dict]:
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data(data: List[dict]):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(BASE_DIR, 'templates', 'index.html'))

@app.get("/api/tools", response_model=List[Tool])
async def get_tools():
    return load_data()

@app.post("/api/tools", response_model=Tool)
async def add_tool(tool: Tool):
    data = load_data()
    # Check if tool already exists
    if any(t['name'] == tool.name for t in data):
        raise HTTPException(status_code=400, detail="Tool with this name already exists")
    
    data.append(tool.dict())
    save_data(data)
    return tool

@app.put("/api/tools/{name}", response_model=Tool)
async def update_tool(name: str, tool: Tool):
    data = load_data()
    for i, t in enumerate(data):
        if t['name'] == name:
            # Update the tool ensuring name consistency or allowing rename if needed,
            # but for simplicity let's stick to updating other fields or full replace if key matches
            # Ideally we might want to allow name change but then we need unique ID.
            # Here we assume name is the ID.
            if name != tool.name:
                 # Check if new name conflicts
                 if any(d['name'] == tool.name for d in data):
                     raise HTTPException(status_code=400, detail="New name already exists")
            
            data[i] = tool.dict()
            save_data(data)
            return tool
    raise HTTPException(status_code=404, detail="Tool not found")

@app.delete("/api/tools/{name}")
async def delete_tool(name: str):
    data = load_data()
    new_data = [t for t in data if t['name'] != name]
    if len(data) == len(new_data):
        raise HTTPException(status_code=404, detail="Tool not found")
    save_data(new_data)
    return {"message": "Tool deleted successfully"}

# Mount templates directory for static files if needed, but for single file strictly serving 
# we can just use FileResponse for root. However, often css/js might be separate.
# For this plan, we are putting everything in index.html or referencing CDN.
