"""
Check what Google Calendar tools are actually available
"""

from composio import Composio
from composio_openai import OpenAIProvider
from dotenv import load_dotenv

load_dotenv()

# Initialize Composio
composio = Composio(provider=OpenAIProvider())

# Get tools for GOOGLECALENDAR toolkit
tools = composio.tools.get(
    user_id="default",
    toolkits=["GOOGLECALENDAR"],
    limit=100
)

print("="*80)
print("GOOGLE CALENDAR TOOLS AVAILABLE")
print("="*80)
print()

# Debug: Check what tools actually look like
print(f"Type of tools: {type(tools)}")
print(f"Number of tools: {len(tools)}")
print()

if len(tools) > 0:
    print("First tool structure:")
    print(f"  Type: {type(tools[0])}")
    print(f"  Dir: {[attr for attr in dir(tools[0]) if not attr.startswith('_')]}")
    print()

# Extract tool names - try different methods
tool_names = []
for i, tool in enumerate(tools):
    if isinstance(tool, dict):
        if 'function' in tool and 'name' in tool['function']:
            tool_names.append(tool['function']['name'])
    elif hasattr(tool, 'function'):
        if hasattr(tool.function, 'name'):
            tool_names.append(tool.function.name)
        elif isinstance(tool.function, dict) and 'name' in tool.function:
            tool_names.append(tool.function['name'])
    
    # Debug first few tools
    if i < 3:
        print(f"Tool {i}: {tool}")

tool_names = sorted(set(tool_names))

print(f"Total tools: {len(tool_names)}")
print()

# Look for create/insert/add event tools
print("CREATE/INSERT/ADD EVENT TOOLS:")
print("-" * 80)
for name in tool_names:
    if any(keyword in name.lower() for keyword in ['create', 'insert', 'add', 'new']):
        print(f"  - {name}")

print()
print("ALL TOOLS:")
print("-" * 80)
for name in tool_names:
    print(f"  - {name}")

print()
print("="*80)
print("LOOKING FOR INSERT SPECIFICALLY:")
print("="*80)
insert_tools = [name for name in tool_names if 'INSERT' in name.upper()]
if insert_tools:
    for tool in insert_tools:
        print(f"  ✓ Found: {tool}")
else:
    print("  ✗ No INSERT tools found")
    print()
    print("  Available event creation tools:")
    for name in tool_names:
        if 'EVENT' in name.upper() and any(word in name.upper() for word in ['CREATE', 'ADD', 'NEW', 'SCHEDULE']):
            print(f"    - {name}")

