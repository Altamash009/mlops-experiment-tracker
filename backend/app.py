
import os

from flask import Flask
from flask_cors import CORS

from routes.auth import auth_bp
from routes.projects import projects_bp
from routes.runs import runs_bp
from routes.parameters import parameters_bp
from routes.metrics import metrics_bp
from routes.artifacts import artifacts_bp
from routes.model_registry import registry_bp
from routes.dashboard import dashboard_bp


# =========================================================
# FLASK APPLICATION
# =========================================================

app = Flask(__name__)


# =========================================================
# CORS CONFIGURATION
# =========================================================

# Local development origins
allowed_origins = [
    "http://localhost:3000",  # Create React App
    "http://localhost:5173"   # Vite
]

# Production frontend URL from environment variables
frontend_url = os.getenv("FRONTEND_URL", "").strip().rstrip("/")

if frontend_url and frontend_url not in allowed_origins:
    allowed_origins.append(frontend_url)

CORS(
    app,
    resources={
        r"/*": {
            "origins": allowed_origins
        }
    }
)


# =========================================================
# BLUEPRINT REGISTRATION
# =========================================================

app.register_blueprint(
    auth_bp,
    url_prefix="/auth"
)

app.register_blueprint(
    projects_bp,
    url_prefix="/projects"
)

app.register_blueprint(
    runs_bp,
    url_prefix="/runs"
)

app.register_blueprint(
    parameters_bp,
    url_prefix="/parameters"
)

app.register_blueprint(
    metrics_bp,
    url_prefix="/metrics"
)

app.register_blueprint(
    artifacts_bp,
    url_prefix="/artifacts"
)

app.register_blueprint(
    registry_bp,
    url_prefix="/registry"
)

app.register_blueprint(
    dashboard_bp,
    url_prefix="/dashboard"
)


# =========================================================
# HEALTH CHECK
# =========================================================

@app.route("/health", methods=["GET"])
def health_check():

    return {
        "status": "healthy",
        "application": "MLOps Experiment Tracker"
    }, 200


# =========================================================
# HOME ROUTE
# =========================================================

@app.route("/")
def home():

    return {
        "message": "MLOps Tracker Backend Running"
    }, 200


# =========================================================
# LOCAL DEVELOPMENT
# =========================================================

if __name__ == "__main__":

    debug_mode = (
        os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )

    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=debug_mode
    )
