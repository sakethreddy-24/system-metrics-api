import psutil
import platform
import socket
import os
from datetime import datetime


def get_cpu_metrics():
    return {
        "usage_percent": psutil.cpu_percent(interval=1),
        "count_logical": psutil.cpu_count(logical=True),
        "count_physical": psutil.cpu_count(logical=False),
        "load_average": list(os.getloadavg()) if hasattr(os, "getloadavg") else None,
        "frequency_mhz": psutil.cpu_freq().current if psutil.cpu_freq() else None,
    }


def get_memory_metrics():
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        "total_mb": round(mem.total / 1024 / 1024, 2),
        "used_mb": round(mem.used / 1024 / 1024, 2),
        "available_mb": round(mem.available / 1024 / 1024, 2),
        "usage_percent": mem.percent,
        "swap_total_mb": round(swap.total / 1024 / 1024, 2),
        "swap_used_mb": round(swap.used / 1024 / 1024, 2),
    }


def get_disk_metrics():
    partitions = []
    for part in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(part.mountpoint)
            partitions.append({
                "mountpoint": part.mountpoint,
                "device": part.device,
                "fstype": part.fstype,
                "total_gb": round(usage.total / 1024 / 1024 / 1024, 2),
                "used_gb": round(usage.used / 1024 / 1024 / 1024, 2),
                "free_gb": round(usage.free / 1024 / 1024 / 1024, 2),
                "usage_percent": usage.percent,
            })
        except PermissionError:
            continue
    return {"partitions": partitions}


def get_all_metrics():
    return {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "cpu": get_cpu_metrics(),
        "memory": get_memory_metrics(),
        "disk": get_disk_metrics(),
    }


def get_system_info():
    return {
        "hostname": socket.gethostname(),
        "platform": platform.system(),
        "platform_version": platform.version(),
        "python_version": platform.python_version(),
        "container_id": socket.gethostname(),
        "app_version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("ENVIRONMENT", "development"),
    }


