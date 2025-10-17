"""
Database Verification Script
Queries the Supabase database to verify all test entries were successfully inserted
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

class DatabaseVerifier:
    """Verify database entries through Composio"""
    
    def __init__(self):
        """Initialize the verifier"""
        self.composio = Composio(provider=OpenAIProvider())
        self.openai = OpenAI()
        self.user_id = "default"
        self.model = "gpt-5"
        self.supabase_project_id = "fxriqpzewclplsbjnlia"
        
        print(f"✓ Database Verifier initialized")
        print(f"  - Supabase Project: {self.supabase_project_id}")
    
    def query_all_entries(self):
        """Query all entries from the ZapierTest table"""
        print(f"\n{'='*80}")
        print(f"Querying Supabase Database")
        print(f"{'='*80}")
        
        # SQL query to get all entries
        sql_query = """
        SELECT id, created_at, message 
        FROM "ZapierTest" 
        ORDER BY id DESC 
        LIMIT 20;
        """
        
        print(f"\nSQL Query:")
        print(sql_query)
        
        # Get Supabase tools
        tools = self.composio.tools.get(
            user_id=self.user_id,
            tools=["SUPABASE_BETA_RUN_SQL_QUERY"],
            limit=100
        )
        
        print(f"✓ Tools retrieved")
        
        # Create prompt
        prompt = f"""
        Execute the following SQL query on the Supabase database with project ID '{self.supabase_project_id}':
        
        {sql_query}
        
        This will retrieve all recent entries from the ZapierTest table.
        """
        
        print(f"\nSending request to OpenAI...")
        
        # Call OpenAI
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
        
        print(f"✓ Response received from OpenAI")
        
        # Execute the function calls
        print(f"\nExecuting query via Composio...")
        result = self.composio.provider.handle_tool_calls(
            response=response,
            user_id=self.user_id
        )
        
        print(f"✓ Query executed successfully")
        
        return result
    
    def verify_test_entries(self):
        """Verify that the test entries exist in the database"""
        print(f"\n{'='*80}")
        print(f" DATABASE VERIFICATION ")
        print(f"{'='*80}\n")
        
        # Query the database
        result = self.query_all_entries()
        
        print(f"\n{'='*80}")
        print(f"Database Query Results")
        print(f"{'='*80}\n")
        
        # Parse results
        if result and len(result) > 0:
            entries = result[0].get('data', {}).get('details', [])
            
            print(f"Total entries retrieved: {len(entries)}\n")
            
            if entries:
                print(f"{'ID':<6} {'Created At':<35} {'Message'}")
                print(f"{'-'*6} {'-'*35} {'-'*40}")
                
                for entry in entries:
                    entry_id = entry.get('id', 'N/A')
                    created_at = entry.get('created_at', 'N/A')
                    message = entry.get('message', 'N/A')
                    
                    # Truncate long messages
                    if len(message) > 60:
                        message = message[:57] + "..."
                    
                    print(f"{entry_id:<6} {created_at:<35} {message}")
                
                # Check for our test entries (IDs 5-14 from the test results)
                test_ids = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
                found_ids = [entry.get('id') for entry in entries]
                
                print(f"\n{'='*80}")
                print(f"Test Entry Verification")
                print(f"{'='*80}\n")
                
                verified_count = 0
                for test_id in test_ids:
                    if test_id in found_ids:
                        print(f"✓ Test entry ID {test_id} found in database")
                        verified_count += 1
                    else:
                        print(f"⚠ Test entry ID {test_id} not found in query results")
                
                print(f"\n{'-'*80}")
                print(f"Verified: {verified_count}/{len(test_ids)} test entries")
                print(f"Success Rate: {(verified_count/len(test_ids)*100):.1f}%")
                
                return {
                    "total_entries": len(entries),
                    "verified_count": verified_count,
                    "expected_count": len(test_ids),
                    "entries": entries,
                    "success": verified_count == len(test_ids)
                }
            else:
                print("⚠ No entries found in the database")
                return {"success": False, "error": "No entries found"}
        else:
            print("✗ Failed to retrieve data from database")
            return {"success": False, "error": "Query failed"}
    
    def save_verification_results(self, results):
        """Save verification results to a file"""
        output_dir = "/Users/maleksibai/Zapier_Project/ZapierTest/test_outputs"
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        verification_file = os.path.join(output_dir, f"database_verification_{timestamp}.json")
        
        with open(verification_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        print(f"\n{'-'*80}")
        print(f"Verification results saved to: {verification_file}")
        print(f"{'-'*80}\n")

def main():
    """Main verification function"""
    verifier = DatabaseVerifier()
    results = verifier.verify_test_entries()
    verifier.save_verification_results(results)
    
    print(f"\n{'='*80}")
    if results.get('success'):
        print(f"✓ DATABASE VERIFICATION SUCCESSFUL")
        print(f"  All test entries have been confirmed in the Supabase database!")
    else:
        print(f"⚠ DATABASE VERIFICATION INCOMPLETE")
        print(f"  Some test entries may not be visible in the query results.")
        print(f"  This could be due to query limits or timing.")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    main()

