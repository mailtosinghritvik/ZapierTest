"""
Comprehensive Testing Suite for Supabase Agent
Tests the agent with multiple dummy WhatsApp message inputs and saves all outputs
"""

import os
import json
from datetime import datetime, timedelta
from supabase_agent import SupabaseAgent

# Create output directory for test results
OUTPUT_DIR = "/Users/maleksibai/Zapier_Project/ZapierTest/test_outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

class TestSupabaseAgent:
    """Comprehensive testing suite for the Supabase Agent"""
    
    def __init__(self):
        """Initialize the test suite"""
        self.agent = SupabaseAgent()
        self.test_results = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
    def generate_dummy_messages(self):
        """Generate various dummy WhatsApp messages for testing"""
        base_time = datetime.now()
        
        dummy_messages = [
            {
                "test_name": "Simple Message",
                "data": {
                    "message_id": "wa_test_001",
                    "timestamp": base_time.isoformat() + "Z",
                    "message": "Hello! This is a simple test message."
                }
            },
            {
                "test_name": "Message with Special Characters",
                "data": {
                    "message_id": "wa_test_002",
                    "timestamp": (base_time + timedelta(seconds=1)).isoformat() + "Z",
                    "message": "Testing special chars: @#$%^&*() and emoji 🎉✨"
                }
            },
            {
                "test_name": "Long Message",
                "data": {
                    "message_id": "wa_test_003",
                    "timestamp": (base_time + timedelta(seconds=2)).isoformat() + "Z",
                    "message": "This is a longer message to test how the system handles more text. " * 5
                }
            },
            {
                "test_name": "Message with Quotes",
                "data": {
                    "message_id": "wa_test_004",
                    "timestamp": (base_time + timedelta(seconds=3)).isoformat() + "Z",
                    "message": "He said \"Hello\" and she replied 'Hi there!'"
                }
            },
            {
                "test_name": "Message with Numbers",
                "data": {
                    "message_id": "wa_test_005",
                    "timestamp": (base_time + timedelta(seconds=4)).isoformat() + "Z",
                    "message": "Order #12345: Total $99.99, Quantity: 3 items"
                }
            },
            {
                "test_name": "Multiline Message",
                "data": {
                    "message_id": "wa_test_006",
                    "timestamp": (base_time + timedelta(seconds=5)).isoformat() + "Z",
                    "message": "Line 1: Introduction\\nLine 2: Details\\nLine 3: Conclusion"
                }
            },
            {
                "test_name": "Message with URLs",
                "data": {
                    "message_id": "wa_test_007",
                    "timestamp": (base_time + timedelta(seconds=6)).isoformat() + "Z",
                    "message": "Check out https://example.com and www.test.com for more info"
                }
            },
            {
                "test_name": "Message with Email",
                "data": {
                    "message_id": "wa_test_008",
                    "timestamp": (base_time + timedelta(seconds=7)).isoformat() + "Z",
                    "message": "Contact me at test@example.com or john.doe@company.org"
                }
            },
            {
                "test_name": "Short Message",
                "data": {
                    "message_id": "wa_test_009",
                    "timestamp": (base_time + timedelta(seconds=8)).isoformat() + "Z",
                    "message": "OK"
                }
            },
            {
                "test_name": "Business Message",
                "data": {
                    "message_id": "wa_test_010",
                    "timestamp": (base_time + timedelta(seconds=9)).isoformat() + "Z",
                    "message": "Meeting scheduled for tomorrow at 2 PM. Please confirm attendance."
                }
            }
        ]
        
        return dummy_messages
    
    def run_test(self, test_name, test_data, test_number):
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
            # Process the message
            result = self.agent.process_whatsapp_message(test_data)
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
        print(" SUPABASE AGENT - COMPREHENSIVE TEST SUITE ")
        print("="*80 + "\n")
        
        # Generate dummy messages
        dummy_messages = self.generate_dummy_messages()
        
        print(f"Generated {len(dummy_messages)} test cases")
        print(f"Output directory: {OUTPUT_DIR}")
        
        # Run each test
        for i, test_case in enumerate(dummy_messages, 1):
            result = self.run_test(
                test_case["test_name"],
                test_case["data"],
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
            "success_rate": f"{(passed_tests/total_tests*100):.1f}%",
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
            f.write(" SUPABASE AGENT - TEST SUMMARY REPORT\n")
            f.write("="*80 + "\n\n")
            f.write(f"Test Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"Total Tests: {total_tests}\n")
            f.write(f"Passed: {passed_tests} ✓\n")
            f.write(f"Failed: {failed_tests} ✗\n")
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
                    f.write(f"   WhatsApp Input: {json.dumps(result['result'].get('whatsapp_input', {}), indent=6)}\n")
                f.write("\n")
        
        print(f"Text report saved to: {text_report_file}")
        print(f"\n{'='*80}\n")

def main():
    """Main function to run the comprehensive test suite"""
    tester = TestSupabaseAgent()
    tester.run_all_tests()

if __name__ == "__main__":
    main()

