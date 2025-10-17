"""
Basic Usage Example - Calendar Agent

This example demonstrates how to use the Calendar Agent to process
WhatsApp messages and manage Google Calendar & Google Meets.
"""

import sys
import os

# Add src to path so we can import the agent
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from calendar_agent import CalendarAgent

def main():
    """Basic usage example"""
    
    print("=" * 80)
    print(" CALENDAR AGENT - BASIC USAGE EXAMPLE")
    print("=" * 80)
    print()
    
    # Initialize the agent
    print("Initializing Calendar Agent...")
    agent = CalendarAgent()
    print()
    
    # Create a sample WhatsApp request
    whatsapp_request = "Schedule a team meeting tomorrow at 3 PM for 1 hour with a Google Meet link"
    
    print("Sample WhatsApp Request:")
    print(f'  "{whatsapp_request}"')
    print()
    
    # Process the request
    print("Processing request...")
    result = agent.process_whatsapp_request(whatsapp_request)
    print()
    
    # Check the result
    print("=" * 80)
    print(" RESULT SUMMARY ")
    print("=" * 80)
    
    print(f"\nRequest: {result['whatsapp_request']}")
    
    if result.get('assistant_response'):
        print(f"\nAssistant Response: {result['assistant_response']}")
    
    if result['openai_response']['tool_calls']:
        print(f"\nTool Calls Made: {len(result['openai_response']['tool_calls'])}")
        for i, tc in enumerate(result['openai_response']['tool_calls'], 1):
            print(f"  {i}. {tc['function']}")
    else:
        print("\nNo tool calls were made")
    
    if result['composio_result']:
        print(f"\nComposio Execution: Completed")
        for i, res in enumerate(result['composio_result'], 1):
            if res.get('successful'):
                print(f"  Result {i}: ✓ Success")
            else:
                print(f"  Result {i}: ✗ Failed")
                if res.get('error'):
                    print(f"    Error: {res['error']}")
    
    print()
    print("=" * 80)

if __name__ == "__main__":
    main()

