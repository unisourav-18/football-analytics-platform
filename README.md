# ⚽ Football Analytics Platform

A football recruitment decision-support platform built using **Python**, **Pandas**, and **Streamlit** on the **StatsBomb Open Data** dataset. The project demonstrates an end-to-end football analytics workflow, from data ingestion and preprocessing to player evaluation and interactive dashboards.

---

## Features

* 📊 Player Explorer with key performance metrics
* ⚖️ Player Comparison dashboard
* 📋 Recruitment Dashboard with filtering and player ranking
* 📝 Automated Scouting Report generation
* 📈 Custom Recruitment Score model for player evaluation

---

## Tech Stack

* Python
* Pandas
* NumPy
* Streamlit
* Matplotlib
* StatsBomb Open Data
* Jupyter Notebook

---

## Project Structure

```text
football-analytics-platform/
│
├── data/
├── notebooks/
├── reports/
├── src/
│   ├── analytics/
│   ├── ingestion/
│   ├── preprocessing/
│   └── utils/
│
├── streamlit_app/
│   ├── app.py
│   └── pages/
│
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

---

## Analytics Workflow

1. Load StatsBomb Open Data.
2. Preprocess and clean event data.
3. Aggregate player-level statistics.
4. Calculate recruitment metrics and scores.
5. Generate scouting reports.
6. Present insights through interactive dashboards.

---

## Dashboards

* **Home** – Project overview and dataset summary
* **Player Explorer** – Individual player analysis and scouting report
* **Player Comparison** – Side-by-side player comparison
* **Recruitment Dashboard** – Filter, rank and shortlist players

---

## Recruitment Score

The recruitment score combines multiple performance indicators, including passing efficiency, goal contribution and expected goals (xG), using weighted percentile rankings. It is intended as a demonstration model to showcase analytical workflows rather than a production scouting model.

---

## Dataset

This project uses the **StatsBomb Open Data** football dataset for educational and portfolio purposes.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd football-analytics-platform
```

Create a virtual environment and install dependencies:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

Run the application:

```bash
streamlit run streamlit_app/app.py
```

---

## Future Improvements

* Position-specific recruitment models
* Advanced player similarity analysis
* Interactive football visualisations
* Team-level tactical analysis
* Machine learning–based player recommendation

---

## Disclaimer

This project was developed for educational and portfolio purposes using the StatsBomb Open Data dataset. The recruitment score is a demonstration model designed to illustrate football analytics concepts and should not be interpreted as a production-ready scouting methodology.
