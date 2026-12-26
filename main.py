from fastapi import FastAPI
from Routers import router
import uvicorn 
app = FastAPI(
    title="Lung Cancer",
    version="1.0.0",
    description="a simple api for lung cancer classification", 
)

app.feature = ['GENDER', 'AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY',
       'PEER_PRESSURE', 'CHRONIC DISEASE', 'FATIGUE ', 'ALLERGY ', 'WHEEZING',
       'ALCOHOL CONSUMING', 'COUGHING', 'SHORTNESS OF BREATH',
       'SWALLOWING DIFFICULTY', 'CHEST PAIN']
app.include_router(router)

@app.get("/") # Health Check
async def root():
    return {"health": 'Online'}

