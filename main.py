from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import supabase

app = FastAPI(title="VoltEdge Monitoring API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TelemetryInput(BaseModel):
    charger_id: str
    power_kw: float
    voltage: float
    temperature: float
    status: str

class FaultInput(BaseModel):
    charger_id: str
    fault_type: str
    severity: str

@app.get("/chargers")
def get_chargers():
    result = supabase.table("chargers").select("*").execute()
    return result.data

@app.post("/telemetry")
def post_telemetry(data: TelemetryInput):
    result = supabase.table("telemetry").insert({
        "charger_id": data.charger_id,
        "power_kw": data.power_kw,
        "voltage": data.voltage,
        "temperature": data.temperature,
        "status": data.status
    }).execute()
    return {"message": "Telemetri modtaget", "data": result.data}

@app.get("/telemetry")
def get_telemetry():
    result = supabase.table("telemetry").select("*").order("timestamp", desc=True).limit(50).execute()
    return result.data

@app.post("/faults")
def post_fault(data: FaultInput):
    result = supabase.table("fault_events").insert({
        "charger_id": data.charger_id,
        "fault_type": data.fault_type,
        "severity": data.severity,
        "resolved": False
    }).execute()
    return {"message": "Fejl registreret", "data": result.data}

@app.get("/faults")
def get_faults():
    result = supabase.table("fault_events").select("*").execute()
    return result.data

@app.get("/dashboard")
def get_dashboard():
    chargers = supabase.table("chargers").select("*").execute()
    faults = supabase.table("fault_events").select("*").eq("resolved", False).execute()
    telemetry = supabase.table("telemetry").select("*").order("timestamp", desc=True).limit(20).execute()

    total = len(chargers.data)
    available = len([c for c in chargers.data if c["status"] == "available"])
    occupied = len([c for c in chargers.data if c["status"] == "occupied"])
    faulted = len([c for c in chargers.data if c["status"] == "faulted"])

    return {
        "total_chargers": total,
        "available": available,
        "occupied": occupied,
        "faulted": faulted,
        "active_faults": len(faults.data),
        "recent_telemetry": telemetry.data
    }