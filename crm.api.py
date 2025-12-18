# crm_api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4
from datetime import datetime

app = FastAPI(title="Cross-Platform CRM")

# ----- Data Models -----
class Lead(BaseModel):
    id: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    status: str = "new"
    created_at: datetime

class LeadCreate(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None

class CallLog(BaseModel):
    id: str
    lead_id: str
    notes: Optional[str] = None
    timestamp: datetime

# ----- In-Memory Storage -----
leads: List[Lead] = []
call_logs: List[CallLog] = []

# ----- Lead Endpoints -----
@app.post("/leads", response_model=Lead)
def create_lead(lead: LeadCreate):
    new_lead = Lead(id=str(uuid4()), name=lead.name, email=lead.email, phone=lead.phone, created_at=datetime.utcnow())
    leads.append(new_lead)
    return new_lead

@app.get("/leads", response_model=List[Lead])
def get_leads():
    return leads

@app.get("/leads/{lead_id}", response_model=Lead)
def get_lead(lead_id: str):
    for lead in leads:
        if lead.id == lead_id:
            return lead
    raise HTTPException(status_code=404, detail="Lead not found")

@app.put("/leads/{lead_id}", response_model=Lead)
def update_lead(lead_id: str, updated: LeadCreate):
    for lead in leads:
        if lead.id == lead_id:
            lead.name = updated.name
            lead.email = updated.email
            lead.phone = updated.phone
            return lead
    raise HTTPException(status_code=404, detail="Lead not found")

@app.delete("/leads/{lead_id}")
def delete_lead(lead_id: str):
    global leads
    leads = [lead for lead in leads if lead.id != lead_id]
    return {"message": "Lead deleted"}

# ----- Call Log Endpoints -----
@app.post("/calls", response_model=CallLog)
def add_call_log(lead_id: str, notes: Optional[str] = None):
    # Check if lead exists
    if not any(lead.id == lead_id for lead in leads):
        raise HTTPException(status_code=404, detail="Lead not found")
    new_log = CallLog(id=str(uuid4()), lead_id=lead_id, notes=notes, timestamp=datetime.utcnow())
    call_logs.append(new_log)
    return new_log

@app.get("/calls/{lead_id}", response_model=List[CallLog])
def get_call_logs(lead_id: str):
    return [log for log in call_logs if log.lead_id == lead_id]

# ----- Health Check -----
@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.utcnow()}
