# Weather Dashboard ETL

<p align="center">
  <img src="weather_dashboard.png" alt="Weather Dashboard Preview" width="900"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python" />
  <img src="https://img.shields.io/badge/ETL-Pipeline-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Storage-SQLite-lightgrey?style=flat-square&logo=sqlite" />
  <img src="https://img.shields.io/badge/Visualisation-Matplotlib-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat-square" />
</p>

---

## Overview

**Weather Dashboard ETL** is a modular Python pipeline that **extracts** live weather data, **transforms** it into structured records, **loads** it into a local SQLite database, and renders a rich interactive **dashboard** with dark/light mode toggle.

The project follows a clean ETL architecture — each stage is isolated in its own module, making it easy to extend, test, or swap components independently.

---

## Features

- **Automated ETL pipeline** — single command runs the full extract → transform → load cycle
- **Persistent storage** — weather records accumulate in a local SQLite database across runs
- **Interactive dashboard** — multi-panel Matplotlib visualisation with live dark/light mode toggle
- **Data quality checks** — numeric validation and null-record filtering in the transform stage
- **Environment-based configuration** — secrets and settings managed via `.env`, never hardcoded
- **Modular design** — each ETL stage is a standalone, independently runnable Python module

---

## Project Structure

```
WeatherDashboardETL/
│
├── extract.py          # Stage 1 — Fetch live weather data
├── transform.py        # Stage 2 — Clean, validate & reshape raw data
├── load.py             # Stage 3 — Persist records to SQLite
├── pipeline.py         # Orchestrator — runs all three stages in sequence
├── visualise.py        # Dashboard — interactive dark/light mode charts
│
├── .env                # Your local secrets (never committed)
├── .env.example        # Template — copy to .env and fill in your values
├── .gitignore          # Excludes venv/, *.db, .env, __pycache__, etc.
└── requirements.txt    # Python dependencies
```

---

## Dashboard Preview

The dashboard renders 4 panels on a dark (or light) themed canvas:

| Panel | Description |
|---|---|
| **Temperature** | Line chart — actual temp, feels-like, and daily min/max band |
| **Humidity** | Bar chart with opacity scaled to humidity level |
| **Wind Speed** | Area line chart |
| **Pressure** | Area line chart |

Six **stat cards** at the top display the latest snapshot values at a glance.
A **Dark / Light Mode** button in the top-right corner redraws the entire dashboard instantly.

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- `pip` (comes with Python)

### 1. Clone the repository

```bash
git clone https://github.com/RishiGupta05/Weather_Dashboard-ETL.git
cd Weather_Dashboard-ETL
```

### 2. Create and activate a virtual environment

```bash
# Create
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Activate (macOS / Linux)
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
# Copy the example file
copy .env.example .env   # Windows
cp .env.example .env     # macOS / Linux
```

Open `.env` and fill in your credentials:

```ini
RAPIDAPI_KEY=your_key_here
RAPIDAPI_HOST=your_host_here
CITY=YourCity,CountryCode
```

> `.env` is listed in `.gitignore` and will never be committed.

---

## Usage

### Run the full ETL pipeline

```bash
python pipeline.py
```

Each run fetches the latest weather data and appends a new record to the database.

### Run individual stages

```bash
python extract.py       # Fetch & print raw weather data
python transform.py     # Transform and display the cleaned DataFrame
python load.py          # Transform + load + print all stored records
```

### Launch the dashboard

```bash
python visualise.py
```

- The dashboard window opens with all charts populated from the database.
- Click **"Light Mode"** / **"Dark Mode"** button (top-right) to toggle themes.
- A snapshot is saved automatically as `weather_dashboard.png`.

> **Tip:** Run `pipeline.py` multiple times before opening the dashboard to build up a time-series history.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.13 |
| HTTP Client | `requests` |
| Data Processing | `pandas` |
| Storage | SQLite (via `sqlite3`) |
| Visualisation | `matplotlib` |
| Configuration | `python-dotenv` |
| Version Control | Git |

---

## Requirements

Install all dependencies with:

```bash
pip install -r requirements.txt
```

Key packages:

```
requests
pandas
matplotlib
python-dotenv
```

---

## Roadmap

- [ ] Scheduled pipeline runs (cron / Windows Task Scheduler)
- [ ] Multi-city support
- [ ] Export dashboard as PDF report
- [ ] Web-based dashboard (Flask / Streamlit)
- [ ] Unit tests for transform and load stages

---

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## Author

**Rishi Gupta**
- GitHub: [@RishiGupta05](https://github.com/RishiGupta05)

---

<p align="center">Made with Python</p>
