"""
Main orchestration module for hotel management multi-agent system.

This module implements the LangGraph workflow that orchestrates all agents
and manages the state transitions throughout the workflow.
"""

from typing import Dict, Any
try:
    from typing import Literal
except ImportError:
    from typing_extensions import Literal

# Try to use langgraph, fall back to our compatibility layer
try:
    from langgraph.graph import StateGraph, START, END
except ImportError:
    from src.utils.graph_compat import StateGraph, START, END

from src.models.state import create_initial_state
from src.agents.booking import booking_agent
from src.agents.housekeeping import housekeeping_agent
from src.agents.customer_service import customer_service_agent


def should_continue_to_housekeeping(state: Dict[str, Any]) -> Literal["housekeeping", "customer_service", END]:
    """
    Conditional routing function to determine next workflow step.
    
    Routing logic:
    - If booking is confirmed -> proceed to housekeeping
    - If booking failed or no booking -> proceed to customer_service
    - From housekeeping -> always proceed to customer_service
    
    Args:
        state: Current workflow state
        
    Returns:
        Next node name: "housekeeping", "customer_service", or END
        
    Example:
        >>> state = {"booking": {"status": "Confirmed"}}
        >>> should_continue_to_housekeeping(state)
        'housekeeping'
    """
    booking = state.get("booking", {})
    booking_status = booking.get("status", "")
    
    if booking_status == "Confirmed":
        return "housekeeping"
    else:
        return "customer_service"


def should_continue_to_customer_service(state: Dict[str, Any]) -> Literal["customer_service", END]:
    """
    Conditional routing function after housekeeping.
    
    Always proceeds to customer service after housekeeping.
    
    Args:
        state: Current workflow state
        
    Returns:
        Always returns "customer_service"
    """
    return "customer_service"


def build_graph() -> StateGraph:
    """
    Build the LangGraph workflow for hotel management system.
    
    Workflow structure:
    1. START -> Booking Agent
    2. Booking Agent -> (conditional routing)
       - If confirmed -> Housekeeping Agent
       - If failed -> Customer Service Agent
    3. Housekeeping Agent -> Customer Service Agent
    4. Customer Service Agent -> END
    
    Returns:
        Compiled LangGraph StateGraph for workflow execution
        
    Example:
        >>> graph = build_graph()
        >>> request = {"customer": "Alice", "room_type": "Suite", "nights": 2}
        >>> state = create_initial_state(request)
        >>> result = graph.invoke(state)
        >>> result["booking"]["status"]
        'Confirmed'
    """
    # Create the state graph
    graph = StateGraph(dict)
    
    # Add nodes for each agent
    graph.add_node("booking", booking_agent)
    graph.add_node("housekeeping", housekeeping_agent)
    graph.add_node("customer_service", customer_service_agent)
    
    # Add edges (connections between agents)
    # Start with booking agent
    graph.add_edge(START, "booking")
    
    # Conditional routing from booking to housekeeping or customer service
    graph.add_conditional_edges(
        "booking",
        should_continue_to_housekeeping,
        {
            "housekeeping": "housekeeping",
            "customer_service": "customer_service",
        }
    )
    
    # From housekeeping to customer service
    graph.add_edge("housekeeping", "customer_service")
    
    # From customer service to end
    graph.add_edge("customer_service", END)
    
    # Compile the graph
    return graph.compile()


def run_workflow(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Run the complete hotel management workflow.
    
    This is the main entry point for executing the multi-agent system.
    It creates the initial state from a request and invokes the workflow.
    
    Args:
        request: Dictionary containing customer request with keys:
                - customer: Customer name (required)
                - room_type: Type of room (default: "Standard")
                - nights: Number of nights (default: 1)
                - check_in: Check-in date (optional)
                - query: Customer service query (optional)
                
    Returns:
        Final state dictionary containing all agent results
        
    Example:
        >>> request = {
        ...     "customer": "John Smith",
        ...     "room_type": "Suite",
        ...     "nights": 3
        ... }
        >>> result = run_workflow(request)
        >>> print(result["booking"]["booking_id"])
    """
    print("\n" + "="*60)
    print("[SYSTEM] Hotel Management Multi-Agent System")
    print("="*60)
    
    # Create initial state
    initial_state = create_initial_state(request)
    
    # Build and run workflow
    graph = build_graph()
    final_state = graph.invoke(initial_state)
    
    print("="*60)
    print("[SUCCESS] Workflow completed successfully!")
    print("="*60 + "\n")
    
    return final_state


if __name__ == "__main__":
    # Example usage
    test_request = {
        "customer": "Alice Johnson",
        "room_type": "Deluxe",
        "nights": 2,
        "check_in": "2026-05-15",
    }
    
    result = run_workflow(test_request)
    
    # Print final state
    print("\n📊 Final Workflow State:")
    print(f"Booking: {result.get('booking', {})}")
    print(f"Housekeeping: {result.get('housekeeping', {})}")
    print(f"Customer Service: {result.get('customer_service', {})}")
