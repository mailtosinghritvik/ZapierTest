"""
Script to analyze test results and identify issues with calendar event creation
"""

import json
import os
from pathlib import Path

def analyze_test_results():
    """Analyze all test outputs to identify issues"""
    
    test_outputs_dir = Path(__file__).parent.parent / "test_outputs"
    
    print("="*80)
    print(" CALENDAR AGENT TEST ANALYSIS")
    print("="*80)
    print()
    
    # Get all test files
    test_files = sorted([f for f in os.listdir(test_outputs_dir) if f.startswith("test_") and f.endswith(".json") and "summary" not in f])
    
    successful_creates = []
    failed_creates = []
    asked_for_clarification = []
    wrong_tool_called = []
    
    for test_file in test_files:
        file_path = test_outputs_dir / test_file
        
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        test_num = data['test_number']
        test_name = data['test_name']
        request = data['result']['whatsapp_request']
        tool_calls = data['result']['openai_response']['tool_calls']
        assistant_response = data['result']['assistant_response']
        composio_result = data['result']['composio_result']
        
        # Determine if this was supposed to create an event
        create_keywords = ['schedule', 'create', 'book', 'set up', 'mark', 'meeting']
        should_create = any(keyword in request.lower() for keyword in create_keywords)
        
        # Determine if this was a list/query operation
        query_keywords = ['show', 'list', 'when am i free', 'find available']
        is_query = any(keyword in request.lower() for keyword in query_keywords)
        
        # Check what happened
        if not tool_calls:
            # No tool calls - asked for clarification
            if should_create and not is_query:
                asked_for_clarification.append({
                    'test_num': test_num,
                    'test_name': test_name,
                    'request': request,
                    'assistant_response': assistant_response
                })
        else:
            # Check if the right tool was called
            tool_names = [tc['function'] for tc in tool_calls]
            
            # For create operations, we expect QUICK_ADD or CREATE_EVENT or INSERT
            create_tools = ['GOOGLECALENDAR_QUICK_ADD', 'GOOGLECALENDAR_CREATE_EVENT', 'GOOGLECALENDAR_INSERT']
            
            if should_create and not is_query:
                if any(tool in tool_names for tool in create_tools):
                    # Check if actually succeeded
                    if composio_result and composio_result[0].get('successful'):
                        successful_creates.append({
                            'test_num': test_num,
                            'test_name': test_name,
                            'request': request,
                            'tool': tool_names[0]
                        })
                    else:
                        failed_creates.append({
                            'test_num': test_num,
                            'test_name': test_name,
                            'request': request,
                            'tool': tool_names[0],
                            'error': composio_result[0].get('error') if composio_result else 'Unknown error'
                        })
                else:
                    # Wrong tool called
                    wrong_tool_called.append({
                        'test_num': test_num,
                        'test_name': test_name,
                        'request': request,
                        'tool_called': tool_names[0],
                        'should_call': 'GOOGLECALENDAR_QUICK_ADD or INSERT'
                    })
    
    # Print results
    print(f"✓ Successfully Created Events: {len(successful_creates)}")
    for item in successful_creates:
        print(f"   Test {item['test_num']:02d}: {item['test_name']}")
        print(f"      Tool: {item['tool']}")
    
    print()
    print(f"⚠ Asked for Clarification (Should Have Created): {len(asked_for_clarification)}")
    for item in asked_for_clarification:
        print(f"   Test {item['test_num']:02d}: {item['test_name']}")
        print(f"      Request: {item['request']}")
        print(f"      Issue: Agent asked for more details instead of creating event")
    
    print()
    print(f"⚠ Called Wrong Tool: {len(wrong_tool_called)}")
    for item in wrong_tool_called:
        print(f"   Test {item['test_num']:02d}: {item['test_name']}")
        print(f"      Request: {item['request']}")
        print(f"      Called: {item['tool_called']}")
        print(f"      Should Call: {item['should_call']}")
    
    print()
    print(f"✗ Failed to Create (Tool Called but Failed): {len(failed_creates)}")
    for item in failed_creates:
        print(f"   Test {item['test_num']:02d}: {item['test_name']}")
        print(f"      Request: {item['request']}")
        print(f"      Tool: {item['tool']}")
        print(f"      Error: {item['error']}")
    
    print()
    print("="*80)
    print("SUMMARY")
    print("="*80)
    total_create_tests = len(successful_creates) + len(asked_for_clarification) + len(wrong_tool_called) + len(failed_creates)
    print(f"Total Create Event Tests: {total_create_tests}")
    print(f"Successfully Created: {len(successful_creates)} ({len(successful_creates)/total_create_tests*100:.0f}%)")
    print(f"Failed (Asked for Clarification): {len(asked_for_clarification)}")
    print(f"Failed (Wrong Tool): {len(wrong_tool_called)}")
    print(f"Failed (Error): {len(failed_creates)}")
    print()
    print(f"Total Issues to Fix: {len(asked_for_clarification) + len(wrong_tool_called) + len(failed_creates)}")
    print()

if __name__ == "__main__":
    analyze_test_results()

