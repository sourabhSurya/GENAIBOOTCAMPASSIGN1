#!/usr/bin/env python
"""Quick test of the workflow"""

from src.models.state import create_initial_state
from src.agents.booking import booking_agent
from src.agents.housekeeping import housekeeping_agent
from src.agents.customer_service import customer_service_agent

# Test 1: Booking agent
print("\n=== Test 1: Booking Agent ===")
state = create_initial_state({'customer': 'John', 'room_type': 'Standard', 'nights': 2})
print(f"Initial workflow_step: {state['workflow_step']}")

state = booking_agent(state)
print(f"Booking status: {state['booking'].get('status')}")
print(f"Workflow_step: {state['workflow_step']}")
print(f"Room: {state['booking'].get('room_number')}")

# Test 2: Housekeeping agent
print("\n=== Test 2: Housekeeping Agent ===")
state = housekeeping_agent(state)
print(f"Housekeeping status: {state['housekeeping'].get('status')}")
print(f"Workflow_step: {state['workflow_step']}")
print(f"Has schedule: {'schedule' in state['housekeeping']}")
print(f"Has checklist: {'checklist' in state['housekeeping']}")

# Test 3: Customer service agent
print("\n=== Test 3: Customer Service Agent ===")
state = customer_service_agent(state)
print(f"Customer service status: {state['customer_service'].get('status')}")
print(f"Workflow_step: {state['workflow_step']}")

print("\n=== ALL TESTS COMPLETE ===")
