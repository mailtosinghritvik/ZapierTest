"""
Comprehensive Testing Suite for Calendar Agent
Tests the agent with multiple dummy WhatsApp request inputs and saves all outputs
"""

import os
import sys
import json
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from calendar_agent import CalendarAgent

# Create output directory for test results
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'test_outputs')
os.makedirs(OUTPUT_DIR, exist_ok=True)

class TestCalendarAgent:
    """Comprehensive testing suite for the Calendar Agent"""
    
    def __init__(self):
        """Initialize the test suite"""
        self.agent = CalendarAgent()
        self.test_results = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
    def generate_test_requests(self):
        """Generate various dummy WhatsApp requests for testing"""
        
        # Calculate dates for dynamic testing
        tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        next_week = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        
        test_requests = [
            {
                "test_name": "Create Simple Event",
                "request": "Schedule a meeting titled 'Team Standup' for tomorrow at 10 AM for 30 minutes"
            },
            {
                "test_name": "Create Event with Google Meet",
                "request": "Create a meeting called 'Product Review' with Google Meet link tomorrow at 2 PM for 1 hour"
            },
            {
                "test_name": "List Events",
                "request": "Show me my calendar events for tomorrow"
            },
            {
                "test_name": "Create Recurring Meeting",
                "request": "Set up a weekly team meeting every Monday at 9 AM for 1 hour"
            },
            {
                "test_name": "Create All-Day Event",
                "request": "Mark tomorrow as 'Conference Day' - all day event"
            },
            {
                "test_name": "Schedule with Multiple Attendees",
                "request": "Schedule 'Project Planning' meeting tomorrow at 3 PM with mailtoritviksingh@gmail.com and sibaimalek6@gmail.com"
            },
            {
                "test_name": "Find Available Time",
                "request": "When am I free tomorrow afternoon?"
            },
            {
                "test_name": "Create Event Next Week",
                "request": f"Book a 'Client Meeting' on {next_week} at 11 AM for 2 hours"
            },
            {
                "test_name": "Quick Event",
                "request": "Lunch meeting at 12:30 PM tomorrow"
            },
            {
                "test_name": "Detailed Event with Description",
                "request": "Create 'Quarterly Review' meeting next Monday 2-4 PM with agenda: discuss Q4 goals, review metrics, plan for Q1"
            }
        ]
        
        return test_requests
    
    def run_test(self, test_name, test_request, test_number):
        """Run a single test and save the output"""
        print(f"\n{'#'*80}")
        print(f"# TEST {test_number}: {test_name}")
        print(f"{'#'*80}\n")
        
        test_result = {
            "test_number": test_number,
            "test_name": test_name,
            "status": "unknown",
            "error": None,
            "result": None
        }
        
        try:
            # Process the request
            result = self.agent.process_whatsapp_request(test_request)
            test_result["status"] = "success"
            test_result["result"] = result
            
            print(f"\n✓ TEST {test_number} PASSED: {test_name}")
            
        except Exception as e:
            test_result["status"] = "failed"
            test_result["error"] = str(e)
            
            print(f"\n✗ TEST {test_number} FAILED: {test_name}")
            print(f"Error: {str(e)}")
        
        # Save individual test output
        test_output_file = os.path.join(
            OUTPUT_DIR,
            f"test_{test_number:03d}_{self.timestamp}.json"
        )
        
        with open(test_output_file, 'w') as f:
            json.dump(test_result, f, indent=2, default=str)
        
        print(f"Output saved to: {test_output_file}")
        
        return test_result
    
    def run_all_tests(self):
        """Run all tests and generate comprehensive report"""
        print("\n" + "="*80)
        print(" CALENDAR AGENT - COMPREHENSIVE TEST SUITE ")
        print("="*80 + "\n")
        
        # Generate test requests
        test_requests = self.generate_test_requests()
        
        print(f"Generated {len(test_requests)} test cases")
        print(f"Output directory: {OUTPUT_DIR}")
        
        # Run each test
        for i, test_case in enumerate(test_requests, 1):
            result = self.run_test(
                test_case["test_name"],
                test_case["request"],
                i
            )
            self.test_results.append(result)
        
        # Generate summary report
        self.generate_summary_report()
    
    def generate_summary_report(self):
        """Generate a comprehensive summary report of all tests"""
        print(f"\n{'='*80}")
        print(f" TEST SUMMARY REPORT ")
        print(f"{'='*80}\n")
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for r in self.test_results if r["status"] == "success")
        failed_tests = sum(1 for r in self.test_results if r["status"] == "failed")
        
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests} ✓")
        print(f"Failed: {failed_tests} ✗")
        if total_tests > 0:
            print(f"Success Rate: {(passed_tests/total_tests*100):.1f}%")
        
        print(f"\nDetailed Results:")
        print(f"{'-'*80}")
        
        for result in self.test_results:
            status_symbol = "✓" if result["status"] == "success" else "✗"
            print(f"{status_symbol} Test {result['test_number']:02d}: {result['test_name']} - {result['status'].upper()}")
            if result["error"]:
                print(f"   Error: {result['error']}")
        
        # Save summary report
        summary_file = os.path.join(
            OUTPUT_DIR,
            f"summary_report_{self.timestamp}.json"
        )
        
        summary = {
            "timestamp": datetime.now().isoformat(),
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": f"{(passed_tests/total_tests*100):.1f}%" if total_tests > 0 else "N/A",
            "test_results": self.test_results
        }
        
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2, default=str)
        
        print(f"\n{'-'*80}")
        print(f"Summary report saved to: {summary_file}")
        
        # Create a readable text report
        text_report_file = os.path.join(
            OUTPUT_DIR,
            f"summary_report_{self.timestamp}.txt"
        )
        
        with open(text_report_file, 'w') as f:
            f.write("="*80 + "\n")
            f.write(" CALENDAR AGENT - TEST SUMMARY REPORT\n")
            f.write("="*80 + "\n\n")
            f.write(f"Test Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"Total Tests: {total_tests}\n")
            f.write(f"Passed: {passed_tests} ✓\n")
            f.write(f"Failed: {failed_tests} ✗\n")
            if total_tests > 0:
                f.write(f"Success Rate: {(passed_tests/total_tests*100):.1f}%\n\n")
            f.write("-"*80 + "\n")
            f.write("DETAILED RESULTS\n")
            f.write("-"*80 + "\n\n")
            
            for result in self.test_results:
                status_symbol = "✓" if result["status"] == "success" else "✗"
                f.write(f"{status_symbol} Test {result['test_number']:02d}: {result['test_name']}\n")
                f.write(f"   Status: {result['status'].upper()}\n")
                if result["error"]:
                    f.write(f"   Error: {result['error']}\n")
                if result["result"]:
                    f.write(f"   Request: {result['result'].get('whatsapp_request', 'N/A')}\n")
                f.write("\n")
        
        print(f"Text report saved to: {text_report_file}")
        print(f"\n{'='*80}\n")

def main():
    """Main function to run the comprehensive test suite"""
    tester = TestCalendarAgent()
    tester.run_all_tests()

if __name__ == "__main__":
    main()

