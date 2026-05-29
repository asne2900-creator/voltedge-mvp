# VoltEdge MVP — Smart EV Charging Infrastructure

## Overview
This repository contains the MVP implementation for VoltEdge Mobility A/S — 
a data-driven monitoring solution for EV charging infrastructure built with 
Domain Driven Design principles and DevSecOps practices.

## Problem Statement
VoltEdge faces challenges with heterogeneous charger hardware, fragmented data, 
and limited real-time visibility across their charging network. This MVP 
demonstrates a microservice-based architecture addressing these challenges 
through telemetry collection, real-time monitoring, and automated fault detection.

## Architecture
The solution follows Domain Driven Design with three core bounded contexts:
- **Charging Operations** — real-time charger monitoring
- **Device Management** — telemetry collection and processing  
- **Operations & Maintenance** — fault detection and registration

## Tech Stack
| Component | Technology |
|-----------|------------|
| API | Python / FastAPI |
| Database | PostgreSQL (Supabase) |
| Container | Docker |
| CI/CD | GitHub Actions |
| Dashboard | HTML / Chart.js |
| Cloud | Azure (target environment) |

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /chargers | Get all chargers and status |
| GET | /telemetry | Get latest telemetry readings |
| POST | /telemetry | Submit telemetry from charger |
| GET | /faults | Get all fault events |
| POST | /faults | Register new fault |
| GET | /dashboard | Get dashboard statistics |

## Getting Started

### Prerequisites
- Python 3.11+
- Docker

### Installation
```bash
pip install -r requirements.txt
```

### Run locally
```bash
uvicorn main:app --reload
```

API available at: `http://localhost:8000`

### Run with Docker
```bash
docker build -t voltedge-mvp .
docker run -p 8000:8000 voltedge-mvp
```

## CI/CD Pipeline
The GitHub Actions pipeline automatically runs on every push to main:
1. Code checkout
2. Python environment setup
3. Dependency installation
4. API structure validation
5. Docker image build

## Project Structure
voltedge-mvp/
├── main.py              # FastAPI application and endpoints
├── database.py          # Supabase connection handler
├── dashboard.html       # Real-time BI dashboard
├── Dockerfile           # Container configuration
├── requirements.txt     # Python dependencies
└── .github/
└── workflows/
└── ci.yml       # CI/CD pipeline configuration

## Related Report
This MVP is developed as part of the 6.2 semester exam at 
Erhvervsakademi København — Design og implementering af digitale løsninger.