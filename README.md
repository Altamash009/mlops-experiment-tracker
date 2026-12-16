# MLOps Experiment Tracker

A full-stack MLOps platform for tracking machine learning experiments, comparing model performance, managing model versions, and monitoring experiments through an interactive dashboard.

The platform provides a centralized workspace where data scientists and ML engineers can record experiment parameters, metrics, and artifacts directly from their Python training scripts using a dedicated Python SDK.

\<p align="center">

**Live Platform:** [https://mlops-tracker-frontend.onrender.com](https://mlops-tracker-frontend.onrender.com)

**Python SDK:** [https://pypi.org/project/mlops-tracker-sdk/](https://pypi.org/project/mlops-tracker-sdk/)

\</p>

---

## Live Demo

| Component         | Link                                                                                                               |
| ----------------- | ------------------------------------------------------------------------------------------------------------------ |
| Web Application   | [https://mlops-tracker-frontend.onrender.com](https://mlops-tracker-frontend.onrender.com)                         |
| Backend API       | [https://mlops-tracker-api.onrender.com](https://mlops-tracker-api.onrender.com)                                   |
| API Health Check  | [https://mlops-tracker-api.onrender.com/health](https://mlops-tracker-api.onrender.com/health)                     |
| Python SDK (PyPI) | [https://pypi.org/project/mlops-tracker-sdk/](https://pypi.org/project/mlops-tracker-sdk/)                         |
| GitHub Repository | [https://github.com/Altamash009/mlops-experiment-tracker](https://github.com/Altamash009/mlops-experiment-tracker) |

---

## Overview

Machine learning development involves experimenting with different algorithms, hyperparameters, datasets, and model configurations.

Without proper experiment tracking, comparing results, reproducing experiments, and identifying the best-performing model can become difficult.

MLOps Experiment Tracker addresses this problem by providing:

- Centralized experiment tracking.
- Hyperparameter and metric logging.
- Artifact management.
- Experiment comparison.
- Model registration and version management.
- Production model promotion.
- Interactive analytics dashboard.
- Python SDK for integrating tracking into existing ML workflows.

The platform is designed to make experiment management easier without requiring developers to build their own tracking infrastructure.

---

## Key Features

### 1. Experiment Tracking

- Create and manage machine learning projects.
- Start and finish experiment runs.
- Record experiment parameters.
- Log evaluation metrics.
- Maintain experiment history and status.

### 2. Model Performance Comparison

- Compare multiple experiment runs.
- Analyze performance metrics side by side.
- Identify the best-performing experiment.
- Rank runs using selected evaluation metrics.

### 3. Artifact Management

- Upload and store experiment artifacts.
- Retrieve previously uploaded artifacts.
- Maintain artifact metadata and checksums.
- Support centralized artifact storage.

### 4. Model Registry

- Register trained models.
- Maintain model versions and lifecycle history.
- Promote models between development and production stages.
- Maintain production model selection.
- View registered models and leaderboard rankings.

### 5. Interactive Dashboard

- View experiment statistics.
- Monitor recent experiment runs.
- Visualize model accuracy.
- Analyze experiment status distribution.
- Explore top-performing models.

### 6. Python SDK

The platform provides a Python SDK that allows developers to integrate experiment tracking directly into their existing machine learning workflows.

- Authenticate using an existing platform account.
- Connect to projects.
- Start and manage runs.
- Log parameters and metrics.
- Integrate tracking into Python training scripts.

---

## Architecture

The platform follows a client-server architecture.

```text
             Machine Learning Project
                       |
                       |
                 Python SDK
                       |
                       v
              Flask REST API
                       |
          +------------+------------+
          |            |            |
          v            v            v
      Experiment    Model        Artifact
      Tracking      Registry     Management
          |            |            |
          +------------+------------+
                       |
                       v
                Neon PostgreSQL
                       |
                       v
               Interactive Dashboard
                       |
                       v
                 React Frontend
```

### Architecture Components

| Component       | Responsibility                         |
| --------------- | -------------------------------------- |
| React Frontend  | User interface and analytics dashboard |
| Flask Backend   | REST API and business logic            |
| Python SDK      | Integration with ML training workflows |
| Neon PostgreSQL | Persistent application database        |
| Cloudinary      | Artifact storage                       |
| Render          | Application deployment and hosting     |

---

## Technology Stack

| Category             | Technologies       |
| -------------------- | ------------------ |
| Programming Language | Python, JavaScript |
| Backend              | Flask, SQLAlchemy  |
| Frontend             | React.js           |
| Styling              | Tailwind CSS       |
| Data Visualization   | Chart.js           |
| Database             | PostgreSQL (Neon)  |
| Authentication       | JWT                |
| SDK                  | Python, Requests   |
| Artifact Storage     | Cloudinary         |
| Deployment           | Render             |
| Package Distribution | PyPI               |
| Version Control      | Git, GitHub        |

---

## Getting Started

### 1. Access the Web Application

Visit:

[https://mlops-tracker-frontend.onrender.com](https://mlops-tracker-frontend.onrender.com)

Create an account or log in to access the experiment tracking dashboard.

### 2. Install the Python SDK

Install the SDK using pip:

```bash
pip install mlops-tracker-sdk
```

PyPI package:

[https://pypi.org/project/mlops-tracker-sdk/](https://pypi.org/project/mlops-tracker-sdk/)

### 3. Connect Your Python Project

Import the SDK into your Python project:

```python
from mlops_tracker import ExperimentTracker

tracker = ExperimentTracker()
```

The SDK automatically connects to the hosted backend:

```text
https://mlops-tracker-api.onrender.com
```

### 4. Authenticate

Use the same credentials that you use to access the web application.

```python
import os
from mlops_tracker import ExperimentTracker

tracker = ExperimentTracker()

tracker.login(
    email=os.getenv("MLOPS_EMAIL"),
    password=os.getenv("MLOPS_PASSWORD")
)
```

Set your credentials as environment variables rather than hardcoding passwords in your source code.

### 5. Track an Experiment

After authentication, connect to your project and track your machine learning experiment.

```python
tracker.set_project("Your Project Name")

tracker.start_run()

tracker.log_param("model", "RandomForest")
tracker.log_param("n_estimators", 100)
tracker.log_param("max_depth", 10)

tracker.log_metric("accuracy", 0.95)
tracker.log_metric("precision", 0.93)
tracker.log_metric("recall", 0.94)

tracker.end_run()
```

Your experiment information can then be viewed through the web dashboard.

**Note:** Create your project in the web application before connecting to it through the SDK.

---

## Example Use Case

Suppose a data scientist is developing a classification model and wants to evaluate multiple algorithms.

Instead of manually recording results in spreadsheets, the developer can use the SDK to log each experiment.

| Experiment | Model               | Accuracy |
| ---------- | ------------------- | -------: |
| Run 1      | Logistic Regression |      89% |
| Run 2      | Random Forest       |      94% |
| Run 3      | Decision Tree       |      91% |

The tracker centralizes these results, allowing the developer to compare runs, identify the best-performing experiment, and manage model versions through the registry.

---

## Repository Structure

```text
mlops-experiment-tracker/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── models/
│   ├── services/
│   ├── sdk/
│   │   ├── src/
│   │   │   └── mlops_tracker/
│   │   ├── pyproject.toml
│   │   └── README.md
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
│
└── README.md
```

---

## Deployment

The application is deployed using Render.

| Service          | Deployment Type    |
| ---------------- | ------------------ |
| Backend API      | Render Web Service |
| Frontend         | Render Static Site |
| Database         | Neon PostgreSQL    |
| Artifact Storage | Cloudinary         |

The Python SDK is independently distributed through PyPI.

---

## Python SDK Release

Current published version:

**v0.1.1**

Install or upgrade:

```bash
pip install --upgrade mlops-tracker-sdk
```

View releases:

[https://pypi.org/project/mlops-tracker-sdk/#history](https://pypi.org/project/mlops-tracker-sdk/#history)

---

## Future Enhancements

Potential areas of further development include:

- Advanced experiment analytics.
- Hyperparameter optimization integrations.
- Additional model evaluation visualizations.
- Expanded artifact and model management.
- Cloud storage provider integrations.
- Automated experiment workflows.

---

## Contributing

Contributions, suggestions, and feedback are welcome.

1. Fork this repository.
2. Create a new feature branch.
3. Make your changes.
4. Submit a pull request.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Author

**Mohd Altamash**

B.Tech Computer Science and Engineering (Data Science & Artificial Intelligence)

GitHub: [https://github.com/Altamash009](https://github.com/Altamash009)

---

\<p align="center">

**Built to simplify machine learning experiment management.**

\</p>
