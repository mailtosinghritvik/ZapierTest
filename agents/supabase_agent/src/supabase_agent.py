"""
Supabase Agent - Processes WhatsApp messages and inserts them into Supabase
using Composio's OpenAI Provider with the SUPABASE_BETA_RUN_SQL_QUERY tool.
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

class SupabaseAgent:
    """Agent to process WhatsApp messages and insert them into Supabase"""
    
    def __init__(self):
        """Initialize the Supabase Agent with Composio and OpenAI"""
        # Initialize Composio client with OpenAI Provider
        self.composio = Composio(provider=OpenAIProvider())
        self.openai = OpenAI()
        
        # User ID as specified
        self.user_id = "default"
        
        # Model to use
        self.model = "gpt-5"
        
        # Supabase project reference ID
        self.supabase_project_id = "fxriqpzewclplsbjnlia"
        
        print(f"✓ Supabase Agent initialized")
        print(f"  - User ID: {self.user_id}")
        print(f"  - Model: {self.model}")
        print(f"  - Supabase Project: {self.supabase_project_id}")
    
    def process_whatsapp_message(self, whatsapp_json):
        """
        Process a WhatsApp message JSON and insert it into Supabase
        
        Args:
            whatsapp_json (dict): JSON containing WhatsApp message data
                Expected format:
                {
                    "message_id": "unique_id",
                    "timestamp": "2025-10-17T12:00:00Z",
                    "message": "Hello, this is a test message"
                }
        
        Returns:
            dict: Result from Composio tool execution
        """
        print(f"\n{'='*80}")
        print(f"Processing WhatsApp Message")
        print(f"{'='*80}")
        
        # Extract data from WhatsApp JSON
        message_id = whatsapp_json.get("message_id", "")
        timestamp = whatsapp_json.get("timestamp", "")
        message_text = whatsapp_json.get("message", "")
        
        print(f"Message ID: {message_id}")
        print(f"Timestamp: {timestamp}")
        print(f"Message: {message_text}")
        
        # Build the SQL INSERT query
        # Note: id column is auto-generated, we only need to insert created_at and message
        sql_query = f"""
        INSERT INTO "ZapierTest" (created_at, message)
        VALUES ('{timestamp}', '{message_text.replace("'", "''")}')
        RETURNING id, created_at, message;
        """
        
        print(f"\nGenerated SQL Query:")
        print(sql_query)
        
        # Get Supabase tools from Composio
        print(f"\n{'='*80}")
        print(f"Fetching Composio Tools")
        print(f"{'='*80}")
        
        tools = self.composio.tools.get(
            user_id=self.user_id,
            tools=["SUPABASE_BETA_RUN_SQL_QUERY"],
            limit=100
        )
        
        print(f"✓ Tools retrieved: {len(tools)} tool(s)")
        
        # Create the prompt for OpenAI to execute the query
        prompt = f"""
        Execute the following SQL query on the Supabase database with project ID '{self.supabase_project_id}':
        
        {sql_query}
        
        This query will insert a WhatsApp message into the ZapierTest table and return the inserted row.
        Make sure to use the SUPABASE_BETA_RUN_SQL_QUERY tool to execute this query.
        """
        
        print(f"\n{'='*80}")
        print(f"Sending Request to OpenAI (Model: {self.model})")
        print(f"{'='*80}")
        print(f"Prompt:\n{prompt}")
        
        # Call OpenAI Chat Completion with Composio tools
        response = self.openai.chat.completions.create(
            model=self.model,
            tools=tools,
            messages=[
                {
                    "role": "system",
                    "content": "You are a Supabase database assistant. Execute SQL queries using the SUPABASE_BETA_RUN_SQL_QUERY tool."
                },
                {
                    "role": "user",
                    "content": prompt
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
            print(f"\n⚠ WARNING: No tool calls detected in the response")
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
        
        return {
            "whatsapp_input": whatsapp_json,
            "sql_query": sql_query,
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
    print(" SUPABASE AGENT - DIRECT TEST ")
    print("="*80 + "\n")
    
    # Create agent
    agent = SupabaseAgent()
    
    # Test with sample WhatsApp message
    test_message = {
        "message_id": "wa_msg_12345",
        "timestamp": "2025-10-17T14:30:00Z",
        "message": "Hello from WhatsApp! This is a test message."
    }
    
    print(f"\nTest WhatsApp Message:")
    print(json.dumps(test_message, indent=2))
    
    # Process the message
    result = agent.process_whatsapp_message(test_message)
    
    print(f"\n{'='*80}")
    print(f"TEST COMPLETED")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    main()

