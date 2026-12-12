# Energy Pipeline
![tests](https://github.com/janajamalll/energy-pipeline/actions/workflows/tests.yml/badge.svg)


## Description

In this project, we work with electricity consumption data from Provence-Alpes-Côte d'Azur and weather data from Marseille. The idea is to clean both datasets and combine them into one table with one row per hour.

## Data sources

- Electricity consumption: ODRÉ (éCO2mix)
- Weather: Open-Meteo

The two CSV files we use are already in the `data/frozen/` folder.

## Installation

First, download the project from GitHub and open the `energy-pipeline` folder in VS Code. Then open a terminal (Terminal > New Terminal).

There are two ways to set up the environment, with uv or with Conda. I used uv for this project.

### With uv

If you don't have uv installed, you can install it by following the instructions here: https://docs.astral.sh/uv/.

Once uv is installed, type this in the terminal:

```
uv sync
```

This creates the environment and installs the libraries that we need for the project.

To make sure everything works, run:

```
uv run python check_setup.py
```

### With Conda

If you use Anaconda instead, open Anaconda Prompt and go to the project folder. Run these commands:

```
conda create -n mlops python=3.12 -y
conda activate mlops
python -m pip install --upgrade pip
pip install -e . --group dev
```

Here we create a new environment, activate it and install the libraries.

To check the installation:

```
python check_setup.py
```

For both methods, if everything is working, you should get the message:

```
All good. You are ready for TP1.
```

## Check and format the code

We use Ruff to check if there are problems in our code, like unused imports for example.

```
uv run ruff check
```

We can also use it to format the code:

```
uv run ruff format
```

If you are using Conda, just remove `uv run` from the commands.

## Run the project

To see the result of our cleaning and joining functions, copy this command into the terminal:

```
uv run python -c "
import pandas as pd
from energy_pipeline.config import load_config
from energy_pipeline.transform import clean_consumption, clean_weather, build_hourly_table

config = load_config()
raw1 = pd.read_csv(config.data_dir / 'frozen' / 'consumption_paca.csv', sep=';')
raw2 = pd.read_csv(config.data_dir / 'frozen' / 'weather_marseille.csv')

consumption = clean_consumption(raw1)
weather = clean_weather(raw2)

hourly = build_hourly_table(consumption, weather)
print(hourly.shape)
print(hourly.head(3))
"
```

Here we read the two CSV files, clean each dataset separately and then join them using the timestamp. We print the shape and the first 3 rows to check the result.

Normally we should get 18190 rows and 9 columns.

For Conda, use the same command without `uv run` and make sure the environment is activated.

## Tests

We created 4 tests.
To run the tests, type in the terminal:

With uv:

```
uv run pytest
```

With Conda:

```
pytest
```

All 4 tests should pass.

## Output columns

| Column | Meaning |
|---|---|
| timestamp | Date and hour in UTC |
| consumption_mw | Average consumption per hour in MW |
| solar_mw | Average solar power in MW |
| wind_mw | Average wind power in MW |
| hydro_mw | Average hydroelectric power in MW |
| thermal_mw | Average thermal power in MW |
| temperature_c | Temperature in °C |
| wind_kmh | Wind speed in km/h |
| humidity_pct | Humidity in % |



## TP2 - Data pipeline

The pipeline follows these steps:

ingest -> validate -> transform -> validate -> save

To run the pipeline with the frozen data:

```bash
uv run python -m energy_pipeline.pipeline --source frozen
```

To run it with data from the APIs:

```bash
uv run python -m energy_pipeline.pipeline --source api --days 10
```

We can run the pipeline multiple times without creating duplicates because we keep only one row for each timestamp.

## TP3
## Automation

- Every time we push something or create a pull request, GitHub automatically runs Ruff to check the code and its formatting, and Pytest to run our tests.
- In TP3, we added a new test to check that negative wind speeds are removed. We now have 11 tests in total, and they all pass.
- Every morning at 05:17 UTC, the pipeline runs automatically to get the data from the last 10 days and update our table if needed.
- We can also run the refresh workflow manually from GitHub.
- We can check if everything worked by going to the Actions tab on GitHub.


### TP5
## Application

Pour lancer l'application Streamlit en local :

```bash
uv run streamlit run app/streamlit_app.py
```

L'application est accessible à l'adresse http://localhost:8501.

Elle contient quatre onglets :

- Indicators : indicateurs et visualisations de la consommation.
- High-demand day : prédiction des journées de forte demande.
- Types of day : visualisation des clusters.
- Monitoring : suivi de la qualité et de la fraîcheur des données.


## TP 6
## Monitoring

Le monitoring permet de surveiller automatiquement la qualité des données après chaque actualisation.

- **Fraîcheur :** les données ne doivent pas dater de plus de 72 heures.
- **Complétude :** il ne doit pas manquer plus de 2 % des heures sur les 30 derniers jours.
- **Drift :** comparaison des distributions des données avec la même période de l'année précédente.
- **Performance du modèle :** calcul de la précision et du recall sur les 30 derniers jours.
- **Clustering :** comparaison des proportions des clusters entre les deux périodes.

Si le contrôle de fraîcheur ou de complétude échoue, le workflow GitHub Actions passe en rouge. Le drift est signalé mais ne bloque pas le workflow.

Le rapport HTML est disponible dans les artifacts GitHub Actions pendant 14 jours. Le fichier `reports/monitoring.json` contient le résumé des résultats.