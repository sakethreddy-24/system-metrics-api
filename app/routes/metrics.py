from flask import Blueprint, jsonify
from app.services.system import (
    get_all_metrics,
    get_cpu_metrics,
    get_memory_metrics,
    get_disk_metrics,
    get_system_info,
)


metrics_bp = Blueprint("metrics", __name__)


@metrics_bp.route("/metrics")
def all_metrics():
    return jsonify(get_all_metrics())


@metrics_bp.route("/metrics/cpu")
def cpu_metrics():
    return jsonify({"cpu":get_cpu_metrics()})


@metrics_bp.route("/metrics/memory")
def memory_metrics():
    return jsonify({"memory": get_cpu_metrics()})

@metrics_bp.route("/metrics/disk")
def disk_metrics():
    return jsonify({"disk":get_disk_metrics()})


@metrics_bp.route("/info")
def system_info():
    return jsonify(get_system_info())
