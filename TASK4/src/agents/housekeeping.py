"""
Housekeeping Agent: Coordinates room maintenance and preparation.

This agent is responsible for:
- Room preparation and cleaning coordination
- Status tracking for room readiness
- Housekeeping task management
- Integration with booking system
"""

from typing import Dict, Any
from datetime import datetime
from src.utils.mocks import get_housekeeping_checklist


def housekeeping_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Coordinate room preparation and housekeeping tasks.
    
    This agent:
    1. Checks if booking is confirmed
    2. Prepares cleaning checklist
    3. Tracks housekeeping status
    4. Prepares room for guest arrival
    
    Args:
        state: Current workflow state dictionary
        
    Returns:
        Updated state with housekeeping information
        
    Example:
        >>> state = {
        ...     "request": {"customer": "Bob"},
        ...     "booking": {"status": "Confirmed", "room_number": "101"},
        ...     "housekeeping": {},
        ...     "workflow_step": 1
        ... }
        >>> result = housekeeping_agent(state)
        >>> result["housekeeping"]["status"]
        'Ready'
    """
    print("[HOUSEKEEPING] Housekeeping Agent: Preparing room...")
    
    state = dict(state)  # Create a copy to avoid mutations
    booking = state.get("booking", {})
    request = state.get("request", {})
    
    # Check if booking was confirmed
    booking_status = booking.get("status", "")
    
    if booking_status != "Confirmed":
        # Skip housekeeping if booking failed
        housekeeping_info = {
            "status": "Skipped",
            "reason": "No confirmed booking - booking failed",
        }
        state["housekeeping"] = housekeeping_info
        state["workflow_step"] = 2
        try:
            print(f"[SKIP] Housekeeping skipped: {housekeeping_info['reason']}")
        except:
            pass
        return state
    
    # Extract housekeeping details from booking
    room_number = booking.get("room_number", "")
    room_type = booking.get("room_type", "Standard")
    check_in = booking.get("check_in", "")
    customer = booking.get("customer", "")
    
    # Get housekeeping checklist for room type
    checklist = get_housekeeping_checklist(room_type)
    
    # Create housekeeping task
    housekeeping_info = {
        "room_id": room_number,
        "room_type": room_type,
        "customer": customer,
        "check_in": check_in,
        "status": "Ready",
        "checklist": checklist,
        "schedule": {
            "start_time": "09:00 AM",
            "estimated_duration": "1-2 hours",
            "assigned_team": f"Housekeeping Team {room_type[0]}",
        },
        "completion_time": datetime.now().isoformat(),
        "assigned_to": f"Housekeeping Team {room_type[0]}",
    }
    
    state["housekeeping"] = housekeeping_info
    state["workflow_step"] = 2
    
    try:
        print(f"[SUCCESS] Room {room_number} prepared for {customer}")
        print(f"   Type: {room_type}")
        print(f"   Tasks completed: {len(checklist)}")
        print(f"   Status: Ready for check-in")
    except:
        pass
    
    return state
