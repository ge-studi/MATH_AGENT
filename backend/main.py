from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Math Routing Agent")

# CORS settings for frontend
origins = [
    "http://localhost:5173",                 # for local dev
    "https://math-agent.netlify.app"        # netlify url
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Math Routing Agent Backend Running"}
