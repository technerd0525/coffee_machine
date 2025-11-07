"""Machine status and maintenance endpoints"""
from fastapi import APIRouter, HTTPException, Depends
from app.models import StatusResponse, FillRequest
from app.coffee_machine import CoffeeMachine
from app.exceptions import ContainerOverflowError

router = APIRouter(prefix="/api", tags=["machine"])


def get_coffee_machine() -> CoffeeMachine:
    """Dependency to get coffee machine instance"""
    from app.main import coffee_machine
    return coffee_machine


def get_storage_manager():
    """Dependency to get storage manager instance"""
    from app.main import storage_manager
    return storage_manager


@router.get("/status", response_model=StatusResponse, summary="Get Machine Status")
async def get_status(storage_manager = Depends(get_storage_manager)):
    """
    Get the current status of the coffee machine.
    
    Returns:
    - Water level and capacity
    - Coffee level and capacity
    - Current status message
    """
    try:
        state = storage_manager.load_state()
        return StatusResponse(
            water_level_ml=state.water_level_ml,
            coffee_level_g=state.coffee_level_g,
            water_capacity_ml=state.water_capacity_ml,
            coffee_capacity_g=state.coffee_capacity_g,
            message="Machine is ready"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving status: {str(e)}")


@router.post("/fill/water", response_model=StatusResponse, summary="Fill Water Container")
async def fill_water(
    request: FillRequest,
    coffee_machine: CoffeeMachine = Depends(get_coffee_machine)
):
    """
    Fill the water container with the specified amount.
    
    - **amount**: Amount in milliliters (must be > 0)
    """
    try:
        result = coffee_machine.fill_water(request.amount)
        return StatusResponse(
            water_level_ml=result["water_level_ml"],
            coffee_level_g=result["coffee_level_g"],
            water_capacity_ml=result["water_capacity_ml"],
            coffee_capacity_g=result["coffee_capacity_g"],
            message=result["message"]
        )
    except ContainerOverflowError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error filling water: {str(e)}")


@router.post("/fill/coffee", response_model=StatusResponse, summary="Fill Coffee Container")
async def fill_coffee(
    request: FillRequest,
    coffee_machine: CoffeeMachine = Depends(get_coffee_machine)
):
    """
    Fill the coffee container with the specified amount.
    
    - **amount**: Amount in grams (must be > 0)
    """
    try:
        result = coffee_machine.fill_coffee(request.amount)
        return StatusResponse(
            water_level_ml=result["water_level_ml"],
            coffee_level_g=result["coffee_level_g"],
            water_capacity_ml=result["water_capacity_ml"],
            coffee_capacity_g=result["coffee_capacity_g"],
            message=result["message"]
        )
    except ContainerOverflowError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error filling coffee: {str(e)}")

