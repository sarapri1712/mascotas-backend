from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.pets.infrastructure.api import router as pet_router

app = FastAPI(
    title="TechSolutions Pet API",
    description="API REST para la gestión de catálogo de mascotas",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pet_router)

