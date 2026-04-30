from fastapi import FastAPI
from pydantic import BaseModel
from agents import generate_marketing_factory

app = FastAPI(title="AI E-commerce Content Factory")

class ProjectRequest(BaseModel):
    product_name: str
    features: str
    target_audience: str

@app.post("/generate_task")
async def create_marketing_task(request: ProjectRequest):
    content = generate_marketing_factory(
        request.product_name, 
        request.features, 
        request.target_audience
    )
    return {
        "status": "success",
        "data": content
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)