from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List,Optional
import uvicorn
import numpy as np
import logging
from pathlib import Path

#making the data model 1st
class TodoItem(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

class Todo
