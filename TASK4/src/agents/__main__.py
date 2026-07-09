"""
Hotel Management Multi-Agent System - Main Entry Point

This module serves as the command-line entry point for the hotel management system.
It handles CLI arguments and invokes the workflow.
"""

import argparse
import sys
from datetime import datetime
from src.main import run_workflow


def main():
    """Main entry point with CLI argument handling."""
    parser = argparse.ArgumentParser(
        description="Hotel Management Multi-Agent System powered by LangGraph"
    )
    
    parser.add_argument(
        "--customer",
        type=str,
        default="Guest",
        help="Customer name (default: Guest)",
    )
    
    parser.add_argument(
        "--room-type",
        type=str,
        default="Standard",
        choices=["Standard", "Deluxe", "Suite"],
        help="Type of room to book (default: Standard)",
    )
    
    parser.add_argument(
        "--nights",
        type=int,
        default=1,
        help="Number of nights (default: 1)",
    )
    
    parser.add_argument(
        "--check-in",
        type=str,
        default=datetime.now().strftime("%Y-%m-%d"),
        help="Check-in date in YYYY-MM-DD format",
    )
    
    parser.add_argument(
        "--query",
        type=str,
        default="",
        help="Customer service query",
    )
    
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug output",
    )
    
    args = parser.parse_args()
    
    # Build request dictionary
    request = {
        "customer": args.customer,
        "room_type": args.room_type,
        "nights": args.nights,
        "check_in": args.check_in,
    }
    
    if args.query:
        request["query"] = args.query
    
    if args.debug:
        print(f"DEBUG: Request payload: {request}")
    
    # Run workflow
    result = run_workflow(request)
    
    if args.debug:
        print("\nDEBUG: Final state:")
        print(f"  Booking: {result.get('booking', {})}")
        print(f"  Housekeeping: {result.get('housekeeping', {})}")
        print(f"  Customer Service: {result.get('customer_service', {})}")


if __name__ == "__main__":
    main()
