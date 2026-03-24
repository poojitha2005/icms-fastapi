from pydantic import BaseModel
from typing import List

class Agent(BaseModel):
    agent_id: str
    name: str
    rank: str
    department: str
    status: str
    skills: List[str]