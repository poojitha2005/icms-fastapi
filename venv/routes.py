from fastapi import APIRouter, Depends, HTTPException
from database import agents
from models import Agent
from auth import verify_headers

router = APIRouter()

@router.post("/agents")
async def create_agent(agent: Agent, rank=Depends(verify_headers)):
    
    # check duplicate agent_id
    existing = await agents.find_one({"agent_id": agent.agent_id})
    if existing:
        raise HTTPException(status_code=400, detail="Agent already exists")

    await agents.insert_one(agent.dict())
    return {"message": "Agent created successfully"}



@router.get("/agents/{agent_id}")
async def get_agent(agent_id: str, rank=Depends(verify_headers)):

    agent = await agents.find_one({"agent_id": agent_id})

    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")


    agent["_id"] = str(agent["_id"])

    return agent