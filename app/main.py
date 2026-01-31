from fastapi import FastAPI
import time, random
from prometheus_client import Counter, Histogram, generate_latest
from starlette.responses import Response

app = FastAPI()

REQUESTS = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"])
LATENCY = Histogram("http_request_latency_seconds", "Request latency")

@app.get("/")
def root():
    with LATENCY.time():
        time.sleep(random.uniform(0.1, 0.6))
        REQUESTS.labels("GET", "/", "200").inc()
        return {"message": "hello observability"}

@app.get("/error")
def error():
    REQUESTS.labels("GET", "/error", "500").inc()
    return Response(status_code=500)

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
