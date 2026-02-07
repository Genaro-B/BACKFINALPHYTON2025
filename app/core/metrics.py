import time

# métricas en memoria
metrics = {
    "db_calls": 0,
    "total_db_time": 0.0
}

def track_db_call(start_time: float):
    elapsed = time.time() - start_time
    metrics["db_calls"] += 1
    metrics["total_db_time"] += elapsed

def get_metrics():
    avg_time = (
        metrics["total_db_time"] / metrics["db_calls"]
        if metrics["db_calls"] > 0 else 0
    )

    return {
        "db_calls": metrics["db_calls"],
        "total_db_time": round(metrics["total_db_time"], 4),
        "average_db_time": round(avg_time, 4)
    }
