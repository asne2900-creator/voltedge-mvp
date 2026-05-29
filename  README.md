# VoltEdge MVP — Smart EV Charging Infrastruktur

## Beskrivelse
Et datadrevet overvågningssystem til VoltEdge Mobility A/S der overvåger ladestandere i realtid og registrerer fejl automatisk. Bygget med Domain Driven Design principper og DevSecOps praksis.

## Problemformulering
Hvordan kan VoltEdge Mobility A/S bruge data fra deres ladestandere til at opdage fejl hurtigere og forbedre driften af deres ladeinfrastruktur gennem en moderne og skalerbar systemarkitektur?

## Arkitektur
Løsningen følger Domain Driven Design med tre centrale bounded contexts:
- **Charging Operations** — realtidsovervågning af ladere
- **Device Management** — telemetriindsamling og behandling
- **Operations & Maintenance** — fejldetektering og registrering

## Teknisk stack
| Komponent | Teknologi |
|-----------|-----------|
| API | Python / FastAPI |
| Database | PostgreSQL (Supabase) |
| Container | Docker |
| CI/CD | GitHub Actions |
| Dashboard | HTML / Chart.js |
| Cloud | Azure (målmiljø) |

## API Endpoints
| Metode | Endpoint | Beskrivelse |
|--------|----------|-------------|
| GET | /chargers | Hent alle ladere og status |
| GET | /telemetry | Hent seneste telemetrimålinger |
| POST | /telemetry | Send telemetridata fra lader |
| GET | /faults | Hent alle fejlhændelser |
| POST | /faults | Registrer ny fejl |
| GET | /dashboard | Hent dashboard statistik |

## Sådan kører du projektet

### Krav
- Python 3.11+
- Docker

### Installation
```bash
pip install -r requirements.txt
```

### Kør lokalt
```bash
uvicorn main:app --reload
```

API tilgængelig på: `http://localhost:8000`

### Kør med Docker
```bash
docker build -t voltedge-mvp .
docker run -p 8000:8000 voltedge-mvp
```

## CI/CD Pipeline
GitHub Actions pipelinen kører automatisk ved hvert push til main:
1. Hent kode
2. Opsæt Python miljø
3. Installer pakker
4. Valider API struktur
5. Byg Docker image

## Projektstruktur
voltedge-mvp/
├── main.py              # FastAPI applikation og endpoints
├── database.py          # Supabase forbindelseshåndtering
├── dashboard.html       # Realtids BI dashboard
├── Dockerfile           # Container konfiguration
├── requirements.txt     # Python pakker
└── .github/
└── workflows/
└── ci.yml       # CI/CD pipeline konfiguration
## Tilknyttet rapport
Dette MVP er udviklet som del af 6.2 semestereksamen på
Erhvervsakademi København — Design og implementering af digitale løsninger.