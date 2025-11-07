"""Main FastAPI application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.coffee_machine import CoffeeMachine
from app.storage import StorageManager
from app.routers import coffee, machine

# Initialize FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description=settings.API_DESCRIPTION
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize storage and coffee machine
storage_manager = StorageManager()
coffee_machine = CoffeeMachine(storage_manager)

# Include routers
app.include_router(coffee.router)
app.include_router(machine.router)


@app.get("/", tags=["root"])
async def root():
    """Root endpoint"""
    return {
        "message": settings.API_TITLE,
        "version": settings.API_VERSION,
        "docs": "/docs"
    }
