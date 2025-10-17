"""
Test a single event with attendees to verify the fix
"""

import sys
from pathlib import Path

# Add parent directory to path to import the agent
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from calendar_agent import CalendarAgent

def main():
    print("="*80)
    print(" TESTING EVENT WITH ATTENDEES (Test 6)")
    print("="*80)
    print()
    
    agent = CalendarAgent()
    
    test_request = "Schedule 'Project Planning' meeting tomorrow at 3 PM with mailtoritviksingh@gmail.com and sibaimalek6@gmail.com"
    
    print(f"\nTest Request: {test_request}")
    print()
    
    result = agent.process_whatsapp_request(test_request)
    
    # Check if event was created
    tool_calls = result['openai_response']['tool_calls']
    
    print("\n" + "="*80)
    print(" RESULT ANALYSIS")
    print("="*80)
    print()
    
    if not tool_calls:
        print("❌ FAILED: No tool calls made")
        return
    
    tool_name = tool_calls[0]['function']
    print(f"Tool Called: {tool_name}")
    
    if tool_name == "GOOGLECALENDAR_CREATE_EVENT":
        print("✅ SUCCESS: Used GOOGLECALENDAR_CREATE_EVENT for event with attendees")
        
        # Check if attendees were included
        import json
        args = json.loads(tool_calls[0]['arguments'])
        if 'attendees' in args:
            print(f"✅ Attendees included: {args['attendees']}")
        else:
            print("⚠️  WARNING: No attendees in arguments")
            
    elif tool_name == "GOOGLECALENDAR_QUICK_ADD":
        print("⚠️  WARNING: Used QUICK_ADD instead of CREATE_EVENT for event with attendees")
        print("    (QUICK_ADD doesn't support attendee emails)")
        
    else:
        print(f"❌ FAILED: Wrong tool called: {tool_name}")
        print("    Expected: GOOGLECALENDAR_CREATE_EVENT")
    
    # Check if composio result shows success
    if result['composio_result'] and result['composio_result'][0].get('successful'):
        print("\n✅ Event created successfully in Google Calendar")
    else:
        print("\n❌ Event creation failed")
    
    print()

if __name__ == "__main__":
    main()

