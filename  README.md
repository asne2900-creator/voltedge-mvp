# VoltEdge MVP — Smart EV Charging Monitoring

## Beskrivelse
Et datadrevet monitoring system til VoltEdge Mobility A/S der overvåger ladestandere i realtid og registrerer fejl automatisk. Bygget med Domain Driven Design principper og DevSecOps praksis.

## Problemformulering
Hvordan kan VoltEdge Mobility udvikle en datadrevet digital løsning, der overvåger ladestandere og identificerer risiko for nedbrud gennem dataanalyse, DDD og DevSecOps?

## Teknisk stack
- **API:** Python / FastAPI
- **Database:** PostgreSQL (Supabase)
- **Container:** Docker
- **CI/CD:** GitHub Actions
- **Dashboard:** HTML / Chart.js

## Sådan kører du projektet

### Installation
```bash
pip install -r requirements.txt
```

### Kør API lokalt
```bash
uvicorn main:app --reload
```

API kører på: http://localhost:8000

## API Endpoints

| Method | Endpoint | Beskrivelse |
|--------|----------|-------------|
| GET | /chargers | Hent alle ladere og status |
| GET | /telemetry | Hent seneste telemetridata |
| POST | /telemetry | Send telemetridata fra lader |
| GET | /faults | Hent alle fejlhændelser |
| POST | /faults | Registrer ny fejl |
| GET | /dashboard | Hent dashboard statistik |

## Sammenhæng med rapport
Dette MVP demonstrerer følgende kapabiliteter:
- **Telemetry Collection** — POST /telemetry modtager realtidsdata fra ladere
- **Realtime Monitoring** — GET /chargers og dashboard viser live status
- **Fault Detection** — POST /faults registrerer fejlhændelser