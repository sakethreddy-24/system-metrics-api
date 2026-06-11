from flask import Blueprint, jsonify
import psutil

health_bp = Blueprint("health",__name__)


@health_bp.route("/health")
def health_check():
    cpu = psutil.cpu_percent(interval=0.1)
    mem = psutil.virtual_memory()
    status = "healthy"

    if cpu > 90 or mem.percent > 95:
        status = "degraded"

    return jsonify({
        "status": status,
        "cpu_percent": cpu,
        "memory_percent": mem.percent,
    }), 200 if status == "healthy" else 503


@health_bp.route("/")
def root():
    return jsonify({
        "service": "system-metrics-api",
        "version": "1.0.0",
        "docs": "/metrics",
    })
