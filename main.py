from fastapi import FastAPI

app = FastAPI(
    title="CI/CD Performance Optimization Platform",
    description="A sample cloud-native app for DevOps CI/CD performance benchmarking.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "CI/CD Performance Optimization Platform Running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics-demo")
def metrics_demo():
    return {
        "pipeline_status": "success",
        "average_build_time_seconds": 42,
        "deployment_environment": "kubernetes"
    }
