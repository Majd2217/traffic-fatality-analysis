# U.S. Traffic Fatality Analysis (FARS 2024)

**Tools:** Python · Pandas · SQLite · Matplotlib  
**Data Source:** NHTSA Fatality Analysis Reporting System (FARS) — 2024 National Dataset  
**Scope:** 36,127 fatal crash records · 39,073 fatalities · 51 states

---

## Overview

The NHTSA Fatality Analysis Reporting System (FARS) captures every fatal motor vehicle crash on U.S. public roads. This project analyzes the 2024 dataset to identify the highest-risk conditions for fatal crashes — including time of day, weather, road type, lighting, and geography — and quantifies where targeted safety interventions would have the greatest impact.

---

## Key Findings

- **Evening hours (7–10pm) are the deadliest**, accounting for 8,783 fatalities (22.8% of all fatal crashes) — more than any other time window including late night
- **74.9% of fatal crashes occur in clear or cloudy weather**, debunking the assumption that adverse weather is the primary risk driver; driver behavior in normal conditions is the dominant factor
- **State highways account for the most fatalities** (10,888) of any road type, followed by U.S. Highways (6,435) and Interstates (4,890)
- **Texas, California, and Florida** account for nearly 29% of all U.S. traffic fatalities combined
- **Pennsylvania ranks 10th nationally** with 1,127 fatalities across 1,060 crashes
- **Rural roads account for 41.2% of fatalities** despite lower traffic volume, indicating significantly higher per-mile fatality risk than urban roads

---

## Business Insight

If the top 3 states (TX, CA, FL) reduced their fatality rates to the national median through targeted interventions — improved lighting, speed enforcement during evening hours, and rural road upgrades — the estimated reduction would exceed **3,000 fewer deaths annually**, with economic impact savings of $10B+ using the NHTSA's $3.5M value-of-statistical-life estimate per fatality.

---

## Project Structure

```
traffic_project/
├── data/
│   ├── accident.csv          # Raw NHTSA FARS 2024 data
│   └── traffic.db            # SQLite database
├── sql/
│   └── analysis.sql          # All analytical queries
├── charts/
│   ├── fatalities_by_time.png
│   ├── fatalities_by_weather.png
│   ├── top_states.png
│   └── rural_urban_lighting.png
├── clean.py                  # Data cleaning + DB load
├── run_analysis.py           # SQL analysis runner
└── charts.py                 # Visualization generation
```

---


## Data Source

National Highway Traffic Safety Administration (NHTSA)  
Fatality Analysis Reporting System (FARS) — 2024 National Dataset  
https://www.nhtsa.gov/file-downloads?p=nhtsa/downloads/FARS/
