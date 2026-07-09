"""
State management for hotel management multi-agent system.

This module defines the shared state object used throughout the workflow,
enabling data exchange between different agents.
"""

from typing import Dict, Any, List
from dataclasses import dataclass, field, asdict
from datetime import datetime


@dataclass
class HotelState:
    """
    Shared state object for hotel management workflow.
    
    This class maintains all data that flows through the multi-agent system,
    ensuring proper state management across agent transitions.
    
    Attributes:
        request: Initial customer request data (customer, room_type, nights, check_in)
        booking: Booking information and confirmation status
        housekeeping: Room preparation and cleaning status
        customer_service: Customer interaction logs and resolution
        errors: List of errors encountered during workflow execution
        workflow_step: Current step in the workflow (0-3)
    """
    request: Dict[str, Any] = field(default_factory=dict)
    booking: Dict[str, Any] = field(default_factory=dict)
    housekeeping: Dict[str, Any] = field(default_factory=dict)
    customer_service: Dict[str, Any] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    workflow_step: int = 0


def create_initial_state(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create an initial state from a customer request.
    
    Args:
        request: Dictionary containing customer request with keys:
                - customer: Customer name
                - room_type: Type of room (Standard, Deluxe, Suite)
                - nights: Number of nights
                - check_in: Check-in date (optional, defaults to today)
    
    Returns:
        Dictionary representing the initial workflow state
        
    Example:
        >>> request = {"customer": "John", "room_type": "Suite", "nights": 2}
        >>> state = create_initial_state(request)
        >>> state["request"]["customer"]
        'John'
    """
    return {
        "request": request,
        "booking": {},
        "housekeeping": {},
        "customer_service": {},
        "errors": [],
        "workflow_step": 0,
    }


def state_to_dict(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert state object to dictionary for serialization/debugging.
    
    Args:
        state: State dictionary from the workflow
        
    Returns:
        Dictionary representation of the state
        
    Example:
        >>> state = create_initial_state({"customer": "Alice"})
        >>> d = state_to_dict(state)
        >>> isinstance(d, dict)
        True
    """
    if isinstance(state, HotelState):
        return asdict(state)
    return state
