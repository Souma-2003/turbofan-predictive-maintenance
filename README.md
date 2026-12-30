
# Turbofan Predictive Maintenance

## Project Overview

This project aims to predict the Remaining Useful Life (RUL) of aircraft turbofan engines using Machine Learning.

The goal is to estimate how many operating cycles an engine can perform before failure, helping anticipate maintenance needs and reduce unexpected equipment failures.

The project uses the NASA C-MAPSS FD001 dataset and implements an end-to-end Machine Learning workflow, from data exploration and feature engineering to model training, evaluation, and API deployment.

## System Architecture

The following diagram illustrates the complete end-to-end architecture of the Turbofan Predictive Maintenance project.

![Turbofan Predictive Maintenance Architecture](reports/figures/architecture.png)

### Main Objectives

- Analyze aircraft engine sensor data.
- Engineer temporal features from sensor measurements.
- Train and evaluate Machine Learning regression models.
- Track experiments using MLflow.
- Develop a prediction API using FastAPI.
- Containerize the application using Docker.
- Automate tests with GitHub Actions.

## Dataset

This project uses the NASA C-MAPSS FD001 dataset, which contains simulated turbofan engine degradation data.

The dataset includes:

- **Training set:** 20,631 records from 100 engines.
- **Test set:** 13,096 records from 100 engines.
- **RUL labels:** 100 values representing the actual Remaining Useful Life of each test engine.

Each record contains:
- Engine identifier (`unit_nr`).
- Operating cycle (`time_cycles`).
- Three operational settings.
- 21 sensor measurements.

The training data contains complete engine trajectories, while the test data contains partial trajectories. The objective is to predict the remaining useful life of each test engine.

## Methodology

The project follows an end-to-end Machine Learning workflow.

### 1. Data Exploration and Preprocessing
- Explore the dataset structure and sensor measurements.
- Analyze sensor distributions and correlations.
- Identify and remove constant sensors.
- Calculate RUL values for the training data.

### 2. Feature Engineering
- Generate rolling mean and rolling standard deviation features.
- Create lag features to capture previous sensor measurements.
- Calculate trend features to represent sensor evolution over time.
- Ensure all temporal features use past observations only.

### 3. Model Training and Evaluation
- Train baseline regression models.
- Compare model performance using MAE, RMSE, and the NASA scoring function.
- Use engine-based validation to avoid data leakage.
- Select and train the final HistGradientBoostingRegressor model.

### 4. Experiment Tracking
- Use MLflow to track model parameters, metrics, and model artifacts.

### 5. API Development and Deployment
- Build a prediction API using FastAPI.
- Validate API inputs and outputs using Pydantic.
- Write automated tests with Pytest.
- Package the application using Docker.
- Automate testing with GitHub Actions.

## Model and Evaluation

Several regression models were evaluated, and HistGradientBoostingRegressor was selected as the final model.

### Final Model
- Algorithm: HistGradientBoostingRegressor.
- Number of iterations: 200.
- Learning rate: 0.05.
- Maximum leaf nodes: 7.
- Number of selected features: 10.

### Evaluation Metrics

The model was evaluated on the official NASA test set using:

- **MAE:** Mean Absolute Error.
- **RMSE:** Root Mean Squared Error.
- **NASA Score:** An asymmetric scoring function that penalizes RUL overestimations more heavily.

### Official Test Results

| Metric | Value |
|---|---:|
| MAE | 23.24 cycles |
| RMSE | 32.02 cycles |
| NASA Score | 24,230.70 |

These results provide an estimate of the model's predictive performance on the official test set.

## API Development

The trained Machine Learning model is exposed through a REST API developed with FastAPI.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability. |
| POST | `/predict` | Predict the Remaining Useful Life of an engine. |

### Input

The `/predict` endpoint receives 10 engineered sensor features as JSON.

### Output

The API returns the predicted Remaining Useful Life in operating cycles.

## API Development

The trained Machine Learning model is exposed through a REST API developed with FastAPI.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability. |
| POST | `/predict` | Predict the Remaining Useful Life of an engine. |

### Input

The `/predict` endpoint receives 10 engineered sensor features as JSON.

### Output

The API returns the predicted Remaining Useful Life in operating cycles.

Example response:

```bash
{
  "predicted_RUL": 164.09,
  "unit": "cycles"
}
```

Interactive API documentation is available through Swagger UI at `/docs`.

## Docker Deployment

The application is containerized using Docker to ensure a consistent and reproducible runtime environment.

### Build the Docker Image

```bash
docker build -t turbofan-rul-api .
```

### Run the Container

```bash
docker run -d --name turbofan-rul-container -p 8000:8000 turbofan-rul-api
```

### Access the API

- API: http://localhost:8000/
- Swagger documentation: http://localhost:8000/docs

## Continuous Integration (CI)

GitHub Actions is used to automate the testing process whenever changes are pushed to the repository or a pull request is created.

The CI workflow performs the following steps:

1. Checks out the repository.
2. Sets up the Python 3.11 environment.
3. Installs the project dependencies.
4. Runs automated tests using Pytest.

This workflow helps ensure that new changes do not break the existing application.

**Workflow status:** The automated test workflow successfully passed on GitHub Actions.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/Souma-2003/turbofan-predictive-maintenance.git
cd turbofan-predictive-maintenance
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 5. Run the API Locally

```powershell
uvicorn turbofan_rul.api.main:app --reload --app-dir src
```

The API will be available at:

http://localhost:8000/docs

### 6. Run Tests

Open another PowerShell terminal from the project directory and activate the virtual environment.

Then execute:

```powershell
$env:PYTHONPATH="src"
pytest -v
```

**Note:** The commands are adapted for Windows PowerShell.

## Project Structure

```text
turbofan-predictive-maintenance/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── artifacts/
│   └── models/
│       └── hgb_selected_10.joblib
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── reports/
│   └── figures/
│       └── architecture.png
│
├── src/
│   └── turbofan_rul/
│       ├── api/
│       │   ├── main.py
│       │   └── schemas.py
│       ├── data/
│       ├── features/
│       └── models/
│           └── loader.py
│
├── tests/
│   └── test_api.py
│
├── Dockerfile
├── requirements.txt
└── README.md
```

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Experiment Tracking | MLflow |
| API Development | FastAPI, Pydantic |
| Testing | Pytest, HTTPX |
| Containerization | Docker |
| Continuous Integration | GitHub Actions |
| Version Control | Git, GitHub |