from fastapi import Header, HTTPException

def verify_headers(x_agency_key: str = Header(...), x_agent_rank: str = Header(...)):

    if x_agency_key != "SECRET123":
        raise HTTPException(status_code=401, detail="Invalid Key")

    return x_agent_rank