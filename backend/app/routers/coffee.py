"""Coffee making endpoints"""
from fastapi import APIRouter, HTTPException, Depends
from app.models import CoffeeResponse
from app.coffee_machine import CoffeeMachine
from app.exceptions import InsufficientResourcesError

router = APIRouter(prefix="/api/make", tags=["coffee"])


def get_coffee_machine() -> CoffeeMachine:
    """Dependency to get coffee machine instance"""
    from app.main import coffee_machine
    return coffee_machine


@router.post("/espresso", response_model=CoffeeResponse, summary="Make an Espresso")
async def make_espresso(coffee_machine: CoffeeMachine = Depends(get_coffee_machine)):
    """
    Make a single espresso.
    
    - **Coffee**: 8g
    - **Water**: 24ml
    """
    try:
        result = coffee_machine.make_espresso()
        return CoffeeResponse(
            success=True,
            message=result["message"],
            water_remaining_ml=result["water_remaining_ml"],
            coffee_remaining_g=result["coffee_remaining_g"]
        )
    except InsufficientResourcesError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error making espresso: {str(e)}")


@router.post("/double-espresso", response_model=CoffeeResponse, summary="Make a Double Espresso")
async def make_double_espresso(coffee_machine: CoffeeMachine = Depends(get_coffee_machine)):
    """
    Make a double espresso.
    
    - **Coffee**: 16g
    - **Water**: 48ml
    """
    try:
        result = coffee_machine.make_double_espresso()
        return CoffeeResponse(
            success=True,
            message=result["message"],
            water_remaining_ml=result["water_remaining_ml"],
            coffee_remaining_g=result["coffee_remaining_g"]
        )
    except InsufficientResourcesError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error making double espresso: {str(e)}")


@router.post("/americano", response_model=CoffeeResponse, summary="Make an Americano")
async def make_americano(coffee_machine: CoffeeMachine = Depends(get_coffee_machine)):
    """
    Make an americano.
    
    - **Coffee**: 16g
    - **Water**: 148ml
    """
    try:
        result = coffee_machine.make_americano()
        return CoffeeResponse(
            success=True,
            message=result["message"],
            water_remaining_ml=result["water_remaining_ml"],
            coffee_remaining_g=result["coffee_remaining_g"]
        )
    except InsufficientResourcesError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error making americano: {str(e)}")

