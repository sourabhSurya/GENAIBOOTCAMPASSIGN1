#!/usr/bin/env python
"""Test runner to check all test functions"""

import sys
sys.path.insert(0, '.')

from tests import test_application

test_functions = [
    ("Required Files", test_application.test_required_files_exist),
    ("State Management", test_application.test_state_management_initial_state),
    ("State to Dict", test_application.test_state_to_dict),
    ("Booking Standard", test_application.test_booking_agent_success_standard),
    ("Booking Deluxe", test_application.test_booking_agent_success_deluxe),
    ("Booking Suite", test_application.test_booking_agent_success_suite),
    ("Booking No Customer", test_application.test_booking_agent_validation_no_customer),
    ("Booking Invalid Room", test_application.test_booking_agent_validation_invalid_room_type),
    ("Booking Invalid Nights", test_application.test_booking_agent_validation_invalid_nights),
    ("Housekeeping Confirmed", test_application.test_housekeeping_agent_when_booking_confirmed),
    ("Housekeeping Failed", test_application.test_housekeeping_agent_skipped_when_booking_failed),
    ("Routing Confirmed", test_application.test_should_continue_to_housekeeping_when_confirmed),
    ("Routing Failed", test_application.test_should_continue_to_customer_service_when_booking_failed),
    ("Routing No Booking", test_application.test_should_continue_to_customer_service_when_no_booking),
    ("Full Workflow Success", test_application.test_full_workflow_success_path),
    ("Full Workflow Failed", test_application.test_full_workflow_booking_failed_path),
]

passed = 0
failed = 0
errors = []

print("\n" + "="*60)
print("RUNNING TEST SUITE")
print("="*60 + "\n")

for test_name, test_func in test_functions:
    try:
        test_func()
        print(f"✓ PASS: {test_name}")
        passed += 1
    except AssertionError as e:
        print(f"✗ FAIL: {test_name}")
        print(f"  Error: {e}")
        failed += 1
        errors.append((test_name, str(e)))
    except Exception as e:
        print(f"✗ ERROR: {test_name}")
        print(f"  Error: {type(e).__name__}: {e}")
        failed += 1
        errors.append((test_name, f"{type(e).__name__}: {e}"))

print("\n" + "="*60)
print(f"RESULTS: {passed} passed, {failed} failed")
print("="*60 + "\n")

if errors:
    print("FAILURES:\n")
    for test_name, error in errors:
        print(f"{test_name}:")
        print(f"  {error}\n")

sys.exit(0 if failed == 0 else 1)
