# SafeVisionX  
AI-Driven Video Analytics for Human–Machine Interaction Safety (Industry 4.0)

## Overview
SafeVisionX is a real-time AI-based safety monitoring system designed for Industry 4.0 environments.  
It uses computer vision and intelligent risk analysis to monitor human–machine interactions, detect unsafe situations, and log safety incidents for analysis and auditing.

The system is designed as a **backend-first, modular, and deployable MVP**, suitable for factory safety pilots and academic research.

---

## Key Objectives
- Monitor human presence near machines in real time
- Quantify safety risk using spatial reasoning
- Detect unsafe human actions (e.g., bending near machines)
- Enforce restricted safety zones
- Log near-miss incidents for safety analytics
- Provide analytics APIs for dashboards and reports

---

## System Architecture (Logical)
1. Live camera/video stream ingestion  
2. AI-based human detection (YOLOv8)  
3. Risk computation (distance + posture + zones)  
4. Near-miss detection & incident logging  
5. Safety analytics through REST APIs  

---

## Features
- Real-time human detection using YOLOv8
- Distance-based risk scoring
- Geometry-based unsafe posture detection
- Restricted zone (geofencing) enforcement
- Near-miss and critical incident logging (CSV)
- Safety analytics APIs (summary & timeline)
- Modular and extensible backend design

---

## Tech Stack
- Language: Python 3.13
- Backend Framework: FastAPI
- Computer Vision: OpenCV
- AI Model: YOLOv8 (Ultralytics)
- Data Storage: CSV (for auditability & simplicity)

---

## Project Structure
SafeVisionX/
├── backend/
│ ├── app/
│ │ ├── main.py # FastAPI entry point
│ │ ├── detector.py # Human detection & risk logic
│ │ ├── risk_engine.py # Distance-based risk calculation
│ │ ├── posture.py # Unsafe posture detection
│ │ ├── zones.py # Restricted safety zones
│ │ ├── logger.py # Incident logging
│ │ ├── analytics.py # Safety analytics APIs
│ │ └── init.py
│ ├── data/
│ │ └── incidents.csv # Safety incident logs
│ └── requirements.txt
└── README.md

---

## How It Works
1. Camera frames are captured in real time
2. YOLOv8 detects humans in each frame
3. Risk is calculated based on:
   - Distance to machine center
   - Unsafe posture inference
   - Restricted zone violations
4. High-risk events are logged as near-miss incidents
5. Analytics APIs summarize and expose safety data

---

## Running the Project

### Install dependencies
```bash
pip install -r backend/requirements.txt


cd backend
uvicorn app.main:app --reload
Access endpoints

Video stream: http://127.0.0.1:8000/video

Analytics summary: http://127.0.0.1:8000/analytics/summary

Analytics timeline: http://127.0.0.1:8000/analytics/timeline
Developed by: [Srikrishna S]
Purpose: Academic project & industrial safety research
