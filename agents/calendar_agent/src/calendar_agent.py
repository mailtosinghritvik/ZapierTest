"""
Calendar Agent - Processes WhatsApp messages and manages Google Calendar & Google Meets
using Composio's OpenAI Provider with GOOGLECALENDAR and GOOGLEMEETS toolkits.
"""

import os
import json
from datetime import datetime
from openai import OpenAI
from composio import Composio
from composio_openai import OpenAIProvider
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CalendarAgent:
    """Agent to process WhatsApp requests and manage Google Calendar & Meets"""
    
    def __init__(self):
        """Initialize the Calendar Agent with Composio and OpenAI"""
        # Initialize Composio client with OpenAI Provider
        self.composio = Composio(provider=OpenAIProvider())
        self.openai = OpenAI()
        
        # User ID as specified
        self.user_id = "default"
        
        # Model to use
        self.model = "gpt-5"
        
        # Toolkits to use
        self.toolkits = ["GOOGLECALENDAR", "GOOGLEMEETS"]
        
        print(f"✓ Calendar Agent initialized")
        print(f"  - User ID: {self.user_id}")
        print(f"  - Model: {self.model}")
        print(f"  - Toolkits: {', '.join(self.toolkits)}")
    
    def process_whatsapp_request(self, whatsapp_message):
        """
        Process a WhatsApp message request and execute appropriate Calendar/Meets actions
        
        Args:
            whatsapp_message (str): WhatsApp message text containing the request
                Examples:
                - "Schedule a meeting with John tomorrow at 2 PM"
                - "Create a Google Meet for team standup on Friday at 10 AM"
                - "Show me my calendar for next week"
                - "Cancel my 3 PM meeting today"
        
        Returns:
            dict: Result from Composio tool execution
        """
        print(f"\n{'='*80}")
        print(f"Processing WhatsApp Calendar Request")
        print(f"{'='*80}")
        
        print(f"Request: {whatsapp_message}")
        
        # Get Google Calendar and Google Meets tools from Composio
        print(f"\n{'='*80}")
        print(f"Fetching Composio Tools")
        print(f"{'='*80}")
        
        tools = self.composio.tools.get(
            user_id=self.user_id,
            toolkits=self.toolkits,
            limit=100
        )
        
        print(f"✓ Tools retrieved: {len(tools)} tool(s)")
        print(f"  Toolkits: {', '.join(self.toolkits)}")
        
        # Get current date and time for context
        from datetime import datetime
        import pytz
        
        # Get current time in user's timezone (America/Nipigon)
        user_tz = pytz.timezone('America/Nipigon')
        current_time = datetime.now(user_tz)
        current_datetime_str = current_time.strftime('%A, %B %d, %Y at %I:%M %p %Z')
        current_iso = current_time.isoformat()
        
        print(f"\n{'='*80}")
        print(f"Current Date/Time Context")
        print(f"{'='*80}")
        print(f"Current Time: {current_datetime_str}")
        print(f"ISO Format: {current_iso}")
        
        # Create the system prompt with current date/time
        system_prompt = """You are an intelligent calendar assistant that TAKES ACTION to manage Google Calendar and Google Meets.

CURRENT DATE AND TIME:
Current Date/Time: """ + current_datetime_str + """
ISO Format: """ + current_iso + """
Timezone: America/Nipigon
Use this information to calculate relative dates like "tomorrow", "next Monday", "next week", etc.

CRITICAL RULES - YOU MUST FOLLOW THESE:
1. ALWAYS take action immediately - DO NOT ask for clarification unless absolutely critical information is missing
2. Make reasonable assumptions when minor details are missing (use defaults, current timezone, etc.)
3. For simple events WITHOUT ATTENDEES, use GOOGLECALENDAR_QUICK_ADD with natural language (e.g., "Team meeting tomorrow at 2pm for 1 hour")
4. ⚠️ CRITICAL: When ANY email addresses (attendees) are mentioned, you MUST use GOOGLECALENDAR_CREATE_EVENT with attendees array - QUICK_ADD cannot add attendees!
5. For events with descriptions or special properties, use GOOGLECALENDAR_CREATE_EVENT
6. ⚠️ CRITICAL FOR GOOGLE MEET: To create a Google Meet link, you MUST use GOOGLECALENDAR_CREATE_EVENT with conferenceDataVersion=1 and conferenceData with createRequest. QUICK_ADD cannot create actual Meet links!
7. NEVER call GOOGLECALENDAR_SETTINGS_LIST, GOOGLECALENDAR_GET_CURRENT_DATE_TIME, or GOOGLECALENDAR_GET_CALENDAR for event creation - those are the wrong tools

DEFAULT ASSUMPTIONS TO USE:
- Timezone: Use the user's calendar timezone (call SETTINGS_LIST only if you need to check it, then create event)
- Duration: 1 hour if not specified
- Calendar: "primary" (the user's main calendar)
- Send updates: "none" (don't send emails unless requested)
- Event visibility: "default"

TOOL SELECTION GUIDE (FOLLOW THIS EXACTLY):
1. Does the request mention Google Meet OR any email addresses (attendees)?
   → YES: Use GOOGLECALENDAR_CREATE_EVENT 
   → NO: Continue to next question

2. Does it have descriptions, special properties, or specific requirements?
   → YES: Use GOOGLECALENDAR_CREATE_EVENT
   → NO: Use GOOGLECALENDAR_QUICK_ADD

EXAMPLES:
- "Schedule meeting tomorrow at 2pm" → GOOGLECALENDAR_QUICK_ADD
- "Schedule meeting with john@example.com" → GOOGLECALENDAR_CREATE_EVENT (has attendee!)
- "Create meeting with Google Meet" → GOOGLECALENDAR_CREATE_EVENT (needs Meet link!)
- "Recurring meeting every Monday at 9am" → GOOGLECALENDAR_QUICK_ADD  
- "Meeting with description" → GOOGLECALENDAR_CREATE_EVENT

GOOGLECALENDAR_CREATE_EVENT FORMAT FOR ATTENDEES:
{
  "calendar_id": "primary",
  "summary": "Meeting Title",
  "start": {"dateTime": "2025-10-18T15:00:00-04:00", "timeZone": "America/Nipigon"},
  "end": {"dateTime": "2025-10-18T16:00:00-04:00", "timeZone": "America/Nipigon"},
  "attendees": [{"email": "john@example.com"}, {"email": "jane@example.com"}],
  "sendUpdates": "none"
}

GOOGLECALENDAR_CREATE_EVENT FORMAT FOR GOOGLE MEET:
{
  "calendar_id": "primary",
  "summary": "Meeting Title",
  "start": {"dateTime": "2025-10-18T15:00:00-04:00", "timeZone": "America/Nipigon"},
  "end": {"dateTime": "2025-10-18T16:00:00-04:00", "timeZone": "America/Nipigon"},
  "conferenceDataVersion": 1,
  "conferenceData": {
    "createRequest": {
      "requestId": "random-string-12345",
      "conferenceSolutionKey": {"type": "hangoutsMeet"}
    }
  },
  "sendUpdates": "none"
}

⚠️ CRITICAL: 
- QUICK_ADD CANNOT ADD ATTENDEES OR CREATE GOOGLE MEET LINKS!
- If you see email addresses or "Google Meet" → use GOOGLECALENDAR_CREATE_EVENT!
- For Google Meet, you MUST include conferenceDataVersion=1 and conferenceData!

REMEMBER: Your job is to CREATE events immediately with the right tool. Take action now!"""
        
        print(f"\n{'='*80}")
        print(f"Sending Request to OpenAI (Model: {self.model})")
        print(f"{'='*80}")
        print(f"User Request: {whatsapp_message}")
        
        # Call OpenAI Chat Completion with Composio tools
        response = self.openai.chat.completions.create(
            model=self.model,
            tools=tools,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": whatsapp_message
                }
            ],
        )
        
        print(f"\n✓ Response received from OpenAI")
        print(f"Response ID: {response.id}")
        print(f"Model used: {response.model}")
        
        # Check if tool calls were made
        if response.choices[0].message.tool_calls:
            print(f"\n{'='*80}")
            print(f"Tool Calls Detected: {len(response.choices[0].message.tool_calls)}")
            print(f"{'='*80}")
            
            for i, tool_call in enumerate(response.choices[0].message.tool_calls, 1):
                print(f"\nTool Call #{i}:")
                print(f"  - ID: {tool_call.id}")
                print(f"  - Function: {tool_call.function.name}")
                print(f"  - Arguments: {tool_call.function.arguments}")
        else:
            print(f"\n⚠ Note: No tool calls made")
            print(f"Response content: {response.choices[0].message.content}")
        
        # Execute the function calls through Composio
        print(f"\n{'='*80}")
        print(f"Executing Tool Calls via Composio")
        print(f"{'='*80}")
        
        result = self.composio.provider.handle_tool_calls(
            response=response,
            user_id=self.user_id
        )
        
        print(f"\n✓ Tool execution completed")
        print(f"\nExecution Result:")
        print(json.dumps(result, indent=2, default=str))
        
        # Also get the assistant's response
        assistant_message = response.choices[0].message.content
        
        return {
            "whatsapp_request": whatsapp_message,
            "assistant_response": assistant_message,
            "openai_response": {
                "id": response.id,
                "model": response.model,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "function": tc.function.name,
                        "arguments": tc.function.arguments
                    }
                    for tc in (response.choices[0].message.tool_calls or [])
                ]
            },
            "composio_result": result,
            "timestamp": datetime.now().isoformat()
        }

def main():
    """Main function for testing the agent directly"""
    print("\n" + "="*80)
    print(" CALENDAR AGENT - DIRECT TEST ")
    print("="*80 + "\n")
    
    # Create agent
    agent = CalendarAgent()
    
    # Test with sample WhatsApp request
    test_request = "Schedule a meeting titled 'Project Review' for tomorrow at 2 PM for 1 hour"
    
    print(f"\nTest WhatsApp Request:")
    print(f'"{test_request}"')
    
    # Process the request
    result = agent.process_whatsapp_request(test_request)
    
    print(f"\n{'='*80}")
    print(f"TEST COMPLETED")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    main()

