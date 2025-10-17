"""
Setup Verification Script
Checks if all necessary environment variables and configurations are in place
"""

import os
from dotenv import load_dotenv

def check_setup():
    """Verify that all necessary setup is complete"""
    print("="*80)
    print(" SUPABASE AGENT - SETUP VERIFICATION ")
    print("="*80 + "\n")
    
    # Load environment variables
    load_dotenv()
    
    required_vars = [
        "OPENAI_API_KEY",
        "COMPOSIO_API_KEY"
    ]
    
    optional_vars = [
        "SUPABASE_URL",
        "SUPABASE_ANON_KEY"
    ]
    
    all_good = True
    
    print("Checking Required Environment Variables:")
    print("-" * 80)
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Mask the key for security
            masked = value[:8] + "..." + value[-4:] if len(value) > 12 else "***"
            print(f"✓ {var}: {masked}")
        else:
            print(f"✗ {var}: NOT SET")
            all_good = False
    
    print("\nChecking Optional Environment Variables:")
    print("-" * 80)
    
    for var in optional_vars:
        value = os.getenv(var)
        if value:
            # Mask for security
            masked = value[:15] + "..." if len(value) > 15 else value
            print(f"✓ {var}: {masked}")
        else:
            print(f"⚠ {var}: NOT SET (optional)")
    
    print("\nChecking Python Packages:")
    print("-" * 80)
    
    packages = [
        ("openai", "OpenAI SDK"),
        ("composio", "Composio Core"),
        ("composio_openai", "Composio OpenAI Provider"),
        ("dotenv", "Python Dotenv")
    ]
    
    for package, name in packages:
        try:
            __import__(package)
            print(f"✓ {name} ({package}): Installed")
        except ImportError:
            print(f"✗ {name} ({package}): NOT INSTALLED")
            all_good = False
    
    print("\nConfiguration:")
    print("-" * 80)
    print(f"User ID: default")
    print(f"Model: gpt-5")
    print(f"Tool: SUPABASE_BETA_RUN_SQL_QUERY")
    print(f"Supabase Project: fxriqpzewclplsbjnlia")
    
    print("\n" + "="*80)
    
    if all_good:
        print("✓ ALL REQUIRED CHECKS PASSED - System is ready!")
    else:
        print("✗ SOME CHECKS FAILED - Please review the errors above")
        print("\nTo fix:")
        print("1. Copy env_example.txt to .env")
        print("2. Fill in your API keys in .env")
        print("3. Run: pip install -r requirements.txt")
    
    print("="*80 + "\n")
    
    return all_good

if __name__ == "__main__":
    check_setup()

