"""
Basic Usage Example - Supabase Agent

This example demonstrates how to use the Supabase Agent to process
WhatsApp messages and insert them into a Supabase database.
"""

import sys
import os

# Add src to path so we can import the agent
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from supabase_agent import SupabaseAgent

def main():
    """Basic usage example"""
    
    print("=" * 80)
    print(" SUPABASE AGENT - BASIC USAGE EXAMPLE")
    print("=" * 80)
    print()
    
    # Initialize the agent
    print("Initializing Supabase Agent...")
    agent = SupabaseAgent()
    print()
    
    # Create a sample WhatsApp message
    whatsapp_message = {
        "message_id": "example_001",
        "timestamp": "2025-10-17T15:00:00Z",
        "message": "Hello from the basic usage example! 🎉"
    }
    
    print("Sample WhatsApp Message:")
    print(f"  Message ID: {whatsapp_message['message_id']}")
    print(f"  Timestamp:  {whatsapp_message['timestamp']}")
    print(f"  Message:    {whatsapp_message['message']}")
    print()
    
    # Process the message
    print("Processing message...")
    result = agent.process_whatsapp_message(whatsapp_message)
    print()
    
    # Check the result
    if result['composio_result'][0]['successful']:
        db_id = result['composio_result'][0]['data']['details'][0]['id']
        print("✓ SUCCESS!")
        print(f"  Database ID: {db_id}")
        print(f"  Created At:  {result['composio_result'][0]['data']['details'][0]['created_at']}")
        print(f"  Message:     {result['composio_result'][0]['data']['details'][0]['message']}")
    else:
        print("✗ FAILED")
        print(f"  Error: {result['composio_result'][0].get('error', 'Unknown error')}")
    
    print()
    print("=" * 80)

if __name__ == "__main__":
    main()

