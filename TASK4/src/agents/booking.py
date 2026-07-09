"""
Booking Agent: Handles room reservations and availability checks.

This agent is responsible for:
- Validating booking requests
- Checking room availability
- Creating booking confirmations
- Calculating costs
- Handling booking modifications
"""

import uuid
from typing import Dict, Any
from datetime import datetime
from src.utils.mocks import (
    get_available_rooms,
    reserve_room,
    calculate_booking_cost,
    ROOM_RATES,
)


def booking_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process booking requests and manage room reservations.
    
    This agent:
    1. Validates customer information
    2. Validates room type and availability
    3. Validates number of nights
    4. Reserves a room if all checks pass
    5. Calculates total cost
    
    Args:
        state: Current workflow state dictionary
        
    Returns:
        Updated state with booking information
        
    Example:
        >>> state = {
        ...     "request": {"customer": "Alice", "room_type": "Standard", "nights": 2},
        ...     "booking": {},
        ...     "errors": [],
        ...     "workflow_step": 0
        ... }
        >>> result = booking_agent(state)
        >>> result["booking"]["status"]
        'Confirmed'
    """
    try:
        print("[BOOKING] Booking Agent: Processing reservation request...")
    except:
        pass
    
    state = dict(state)  # Create a copy to avoid mutations
    request = state.get("request", {})
    
    # Extract request parameters
    customer = request.get("customer", "").strip()
    room_type = request.get("room_type", "Standard")
    nights = request.get("nights", 1)
    check_in = request.get("check_in", datetime.now().strftime("%Y-%m-%d"))
    
    errors = state.get("errors", []).copy()
    
    # Validation: Customer name
    if not customer or len(customer) == 0:
        booking_info = {
            "status": "Failed",
            "reason": "Invalid customer name",
            "error": "Customer name cannot be empty",
        }
        errors.append("Customer name is required")
        state["booking"] = booking_info
        state["errors"] = errors
        state["workflow_step"] = 1
        try:
            print(f"[FAILED] Booking failed: {booking_info['reason']}")
        except:
            pass
        return state
    
    # Validation: Room type exists
    if room_type not in ROOM_RATES:
        booking_info = {
            "status": "Failed",
            "reason": f"Invalid room type: {room_type}",
            "available_types": list(ROOM_RATES.keys()),
        }
        errors.append(f"Room type '{room_type}' is not available")
        state["booking"] = booking_info
        state["errors"] = errors
        state["workflow_step"] = 1
        try:
            print(f"[FAILED] Booking failed: {booking_info['reason']}")
        except:
            pass
        return state
    
    # Validation: Number of nights
    if not isinstance(nights, int) or nights <= 0:
        booking_info = {
            "status": "Failed",
            "reason": "Invalid number of nights",
            "error": "Number of nights must be a positive integer",
        }
        errors.append("Number of nights must be greater than 0")
        state["booking"] = booking_info
        state["errors"] = errors
        state["workflow_step"] = 1
        try:
            print(f"[FAILED] Booking failed: {booking_info['reason']}")
        except:
            pass
        return state
    
    # Check room availability
    available_rooms = get_available_rooms(room_type)
    if not available_rooms:
        booking_info = {
            "status": "Failed",
            "reason": f"No {room_type} rooms available",
            "requested_type": room_type,
        }
        errors.append(f"No {room_type} rooms available for the requested dates")
        state["booking"] = booking_info
        state["errors"] = errors
        state["workflow_step"] = 1
        try:
            print(f"[FAILED] Booking failed: {booking_info['reason']}")
        except:
            pass
        return state
    
    # Reserve room
    room_number = reserve_room(room_type)
    if not room_number:
        booking_info = {
            "status": "Failed",
            "reason": "Failed to reserve room",
        }
        errors.append("Room reservation system error")
        state["booking"] = booking_info
        state["errors"] = errors
        state["workflow_step"] = 1
        try:
            print(f"[FAILED] Booking failed: {booking_info['reason']}")
        except:
            pass
        return state
    
    # Calculate cost
    total_cost = calculate_booking_cost(room_type, nights)
    
    # Create booking confirmation
    booking_id = f"BK{uuid.uuid4().hex[:8].upper()}"
    
    booking_info = {
        "booking_id": booking_id,
        "customer": customer,
        "room_type": room_type,
        "room_number": room_number,
        "check_in": check_in,
        "check_out": request.get("check_out"),
        "nights": nights,
        "status": "Confirmed",
        "total_cost": int(total_cost),
        "timestamp": datetime.now().isoformat(),
    }
    
    state["booking"] = booking_info
    state["errors"] = errors
    state["workflow_step"] = 1
    
    try:
        print(f"[SUCCESS] Booking confirmed: {booking_id}")
        print(f"   Customer: {customer}")
        print(f"   Room: {room_number} ({room_type})")
        print(f"   Cost: ${total_cost:.0f}")
    except:
        pass
    
    return state
