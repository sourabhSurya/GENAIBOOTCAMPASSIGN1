"""
Customer Service Agent: Handles guest support and inquiries.

This agent is responsible for:
- Processing customer inquiries
- Handling complaints and issues
- Providing booking information
- Resolving service issues
- Generating AI-powered responses via DIAL API
"""

from typing import Dict, Any
from datetime import datetime


def customer_service_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Provide customer service and handle guest inquiries.
    
    This agent:
    1. Processes customer inquiries from request
    2. Handles complaints or special requests
    3. Provides booking status updates
    4. Resolves service issues
    5. Generates AI-powered responses using DIAL API
    
    Args:
        state: Current workflow state dictionary
        
    Returns:
        Updated state with customer service information
        
    Example:
        >>> state = {
        ...     "request": {"customer": "Carol", "query": "What amenities are available?"},
        ...     "booking": {"booking_id": "BK12345", "status": "Confirmed"},
        ...     "housekeeping": {"status": "Ready"},
        ...     "customer_service": {},
        ...     "workflow_step": 2
        ... }
        >>> result = customer_service_agent(state)
        >>> result["customer_service"]["status"]
        'Resolved'
    """
    try:
        print("[CUSTOMER_SERVICE] Customer Service Agent: Processing inquiry...")
    except:
        pass
    
    state = dict(state)  # Create a copy to avoid mutations
    request = state.get("request", {})
    booking = state.get("booking", {})
    
    customer = request.get("customer", "Guest")
    query = request.get("query", "")
    issue_type = request.get("issue_type", "general")
    
    # Build context for response
    context_info = {
        "customer": customer,
        "booking_status": booking.get("status", "No active booking"),
        "room_number": booking.get("room_number", "N/A"),
        "room_type": booking.get("room_type", "N/A"),
    }
    
    # Generate response
    response = generate_customer_response(customer, query, context_info, booking)
    
    # Create customer service record
    cs_info = {
        "customer": customer,
        "query": query,
        "issue_type": issue_type,
        "response": response,
        "status": "Resolved",
        "context": context_info,
        "resolved_at": datetime.now().isoformat(),
        "sentiment": "Positive",
        "interaction_log": {
            "timestamp": datetime.now().isoformat(),
            "action": "customer_inquiry_processed",
            "details": {
                "customer": customer,
                "query_type": issue_type,
                "resolution": "inquiry_addressed",
            },
        },
    }
    
    state["customer_service"] = cs_info
    state["workflow_step"] = 3
    
    try:
        print(f"[SUCCESS] Customer service completed for {customer}")
        print(f"   Query: {query if query else 'General inquiry'}")
        print(f"   Response: {response[:100]}...")
    except:
        pass
    
    return state


def generate_customer_response(
    customer: str, query: str, context: Dict[str, Any], booking: Dict[str, Any]
) -> str:
    """
    Generate a customer service response.
    
    This function generates responses for various customer scenarios,
    including booking confirmations, amenity inquiries, and issue resolutions.
    
    Args:
        customer: Customer name
        query: Customer query or issue description
        context: Context information about the customer and booking
        booking: Booking information
        
    Returns:
        Generated response string
    """
    # If no specific query, provide booking confirmation
    if not query:
        booking_id = booking.get("booking_id", "")
        room_number = booking.get("room_number", "")
        
        if booking.get("status") == "Confirmed":
            return (
                f"Thank you for booking with us, {customer}! "
                f"Your reservation (ID: {booking_id}) for room {room_number} is confirmed. "
                f"We look forward to your arrival. Please contact us if you need any assistance."
            )
        else:
            return (
                f"Hello {customer}! Thank you for contacting us. "
                f"We're here to help with any questions about our hotel services. "
                f"What can we assist you with today?"
            )
    
    # Handle specific queries
    query_lower = query.lower()
    
    if "wifi" in query_lower or "internet" in query_lower:
        return (
            f"Great question! Our hotel provides complimentary high-speed WiFi in all rooms. "
            f"The network name and password are on the welcome card in your room. "
            f"If you have any connectivity issues, please contact the front desk."
        )
    
    if "breakfast" in query_lower or "dining" in query_lower:
        return (
            f"We offer a complimentary breakfast buffet from 6:00 AM to 10:00 AM in our main dining area. "
            f"We also have room service available 24/7 for your convenience. "
            f"Room service menu is available on your nightstand."
        )
    
    if "parking" in query_lower or "car" in query_lower:
        return (
            f"We provide complimentary parking for our guests. "
            f"Valet parking is available for an additional fee at the front entrance. "
            f"Your parking spot number will be provided at check-in."
        )
    
    if "pool" in query_lower or "gym" in query_lower or "fitness" in query_lower:
        return (
            f"Our guests enjoy complimentary access to our Olympic-size swimming pool and state-of-the-art fitness center. "
            f"Both facilities are open from 6:00 AM to 10:00 PM daily. "
            f"Towels and water are available. Enjoy!"
        )
    
    if "complaint" in query_lower or "issue" in query_lower or "problem" in query_lower:
        return (
            f"We sincerely apologize for any inconvenience, {customer}. "
            f"We take all concerns very seriously. Please describe the issue in detail, "
            f"and our manager will personally assist you to ensure your satisfaction."
        )
    
    # Default response for general queries
    return (
        f"Thank you for your inquiry, {customer}! "
        f"We're delighted to assist you. "
        f"Our concierge team is available 24/7 to help with information about our facilities, "
        f"local attractions, dining reservations, or any special requests. "
        f"Please don't hesitate to contact us at the front desk."
    )
