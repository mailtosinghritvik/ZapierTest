"""
Batch Processing Example - Supabase Agent

This example demonstrates how to process multiple WhatsApp messages
in a batch operation.
"""

import sys
import os
import json
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from supabase_agent import SupabaseAgent

def main():
    """Batch processing example"""
    
    print("=" * 80)
    print(" SUPABASE AGENT - BATCH PROCESSING EXAMPLE")
    print("=" * 80)
    print()
    
    # Initialize the agent
    agent = SupabaseAgent()
    
    # Create multiple WhatsApp messages
    base_time = datetime.now()
    messages = [
        {
            "message_id": f"batch_{i:03d}",
            "timestamp": (base_time + timedelta(seconds=i)).isoformat() + "Z",
            "message": f"Batch message #{i}: This is a test message in a batch operation."
        }
        for i in range(1, 6)  # 5 messages
    ]
    
    print(f"Processing {len(messages)} messages in batch...")
    print()
    
    # Process each message and track results
    results = []
    for i, msg in enumerate(messages, 1):
        print(f"[{i}/{len(messages)}] Processing message {msg['message_id']}...")
        
        try:
            result = agent.process_whatsapp_message(msg)
            
            if result['composio_result'][0]['successful']:
                db_id = result['composio_result'][0]['data']['details'][0]['id']
                results.append({
                    "message_id": msg['message_id'],
                    "status": "success",
                    "database_id": db_id
                })
                print(f"    ✓ Success - Database ID: {db_id}")
            else:
                error = result['composio_result'][0].get('error', 'Unknown error')
                results.append({
                    "message_id": msg['message_id'],
                    "status": "failed",
                    "error": error
                })
                print(f"    ✗ Failed - Error: {error}")
        
        except Exception as e:
            results.append({
                "message_id": msg['message_id'],
                "status": "error",
                "error": str(e)
            })
            print(f"    ✗ Error - {str(e)}")
        
        print()
    
    # Summary
    print("=" * 80)
    print(" BATCH PROCESSING SUMMARY")
    print("=" * 80)
    
    total = len(results)
    successful = sum(1 for r in results if r['status'] == 'success')
    failed = sum(1 for r in results if r['status'] in ['failed', 'error'])
    
    print(f"Total Messages:  {total}")
    print(f"Successful:      {successful} ✓")
    print(f"Failed:          {failed} ✗")
    print(f"Success Rate:    {(successful/total*100):.1f}%")
    print()
    
    # Save results to file
    output_file = f"batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"Results saved to: {output_file}")
    print("=" * 80)

if __name__ == "__main__":
    main()

