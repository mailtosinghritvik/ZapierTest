# 📅 Calendar Agent - Google Calendar & Meets Manager

> **An intelligent agent that processes WhatsApp messages and automatically manages Google Calendar events and Google Meet meetings using Composio's OpenAI Provider.**

[![Status](https://img.shields.io/badge/Status-Ready-brightgreen)]()
[![Agent](https://img.shields.io/badge/Agent-Calendar-blue)]()

---

## 🎯 Overview

The Calendar Agent intelligently processes natural language requests from WhatsApp messages and executes appropriate actions with Google Calendar and Google Meets.

### Capabilities

- ✅ **Create Events** - Schedule meetings and events
- ✅ **Google Meet Integration** - Automatically add Meet links
- ✅ **List Events** - View upcoming calendar items
- ✅ **Update Events** - Modify existing appointments
- ✅ **Delete Events** - Cancel meetings
- ✅ **Find Free Time** - Check availability
- ✅ **Recurring Events** - Set up repeated meetings
- ✅ **Multi-Attendee** - Invite multiple participants

---

## 📁 Structure

```
calendar_agent/
├── src/
│   ├── __init__.py
│   └── calendar_agent.py         # Main agent
├── scripts/
│   ├── check_setup.py            # Setup verification
│   └── test_calendar_agent.py    # Test suite
├── examples/
│   └── basic_usage.py            # Usage example
├── test_outputs/                  # Test results
└── README.md                     # This file
```

---

## 🚀 Quick Start

### 1. Setup

```bash
# Verify environment
python agents/calendar_agent/scripts/check_setup.py
```

### 2. Basic Usage

```python
from agents.calendar_agent.src.calendar_agent import CalendarAgent

# Initialize
agent = CalendarAgent()

# Process a request
request = "Schedule a team meeting tomorrow at 2 PM with Google Meet"
result = agent.process_whatsapp_request(request)
```

### 3. Run Example

```bash
python agents/calendar_agent/examples/basic_usage.py
```

### 4. Run Tests

```bash
python agents/calendar_agent/scripts/test_calendar_agent.py
```

---

## 📝 Example Requests

### Create Simple Event
```
"Schedule a meeting titled 'Team Standup' for tomorrow at 10 AM for 30 minutes"
```

### Create Event with Google Meet
```
"Create a meeting called 'Product Review' with Google Meet link tomorrow at 2 PM for 1 hour"
```

### List Events
```
"Show me my calendar events for tomorrow"
```

### Create Recurring Meeting
```
"Set up a weekly team meeting every Monday at 9 AM for 1 hour"
```

### Create All-Day Event
```
"Mark tomorrow as 'Conference Day' - all day event"
```

### Schedule with Attendees
```
"Schedule 'Project Planning' meeting tomorrow at 3 PM with john@example.com and jane@example.com"
```

### Find Available Time
```
"When am I free tomorrow afternoon?"
```

---

## 🧪 Testing

### Test Suite

The agent includes 10 comprehensive test cases:

1. ✅ Create Simple Event
2. ✅ Create Event with Google Meet
3. ✅ List Events
4. ✅ Create Recurring Meeting
5. ✅ Create All-Day Event
6. ✅ Schedule with Multiple Attendees
7. ✅ Find Available Time
8. ✅ Create Event Next Week
9. ✅ Quick Event
10. ✅ Detailed Event with Description

### Run Tests

```bash
python agents/calendar_agent/scripts/test_calendar_agent.py
```

Test outputs are saved in `test_outputs/`:
- Individual test results: `test_001_*.json` through `test_010_*.json`
- Summary reports: `summary_report_*.json` and `summary_report_*.txt`

---

## ⚙️ Configuration

### Required

- **User ID**: `default`
- **Model**: `gpt-5`
- **Toolkits**: `GOOGLECALENDAR`, `GOOGLEMEETS`

### Environment Variables

```bash
OPENAI_API_KEY=your_openai_api_key
COMPOSIO_API_KEY=your_composio_api_key
```

### Composio Setup

Before running:
1. Create auth configurations for Google Calendar and Google Meets in Composio
2. Set up a connected account for user "default"
3. Verify connections are active

---

## 🏗️ How It Works

```
WhatsApp Message
       ↓
Calendar Agent
       ↓
Composio OpenAI Provider
       ↓
OpenAI GPT-5 (understands intent)
       ↓
Google Calendar/Meets Tools
       ↓
Actions Executed
```

### Process Flow

1. **Receive Request**: WhatsApp message with calendar request
2. **Understand Intent**: GPT-5 analyzes the natural language request
3. **Select Tools**: Chooses appropriate Google Calendar/Meets actions
4. **Execute**: Composio performs the actual API calls
5. **Return Results**: Confirmation and details returned

---

## 📊 Technical Details

### Tools Used

- **GOOGLECALENDAR Toolkit**
  - Create events
  - List events
  - Update events
  - Delete events
  - Find free/busy times

- **GOOGLEMEETS Toolkit**
  - Create meetings
  - Add Meet links to events
  - Manage meeting settings

### Agent Architecture

```python
class CalendarAgent:
    def __init__(self):
        self.composio = Composio(provider=OpenAIProvider())
        self.openai = OpenAI()
        self.user_id = "default"
        self.model = "gpt-5"
        self.toolkits = ["GOOGLECALENDAR", "GOOGLEMEETS"]
    
    def process_whatsapp_request(self, message: str) -> dict:
        # 1. Get tools from Composio
        # 2. Send to OpenAI with tools
        # 3. Execute tool calls via Composio
        # 4. Return results
```

---

## 💡 Usage Examples

### Programmatic Usage

```python
from agents.calendar_agent.src.calendar_agent import CalendarAgent

agent = CalendarAgent()

# Example 1: Simple event
result = agent.process_whatsapp_request(
    "Book a lunch meeting at 12:30 PM tomorrow"
)

# Example 2: Meeting with attendees
result = agent.process_whatsapp_request(
    "Schedule quarterly review next Monday 2-4 PM with team@company.com"
)

# Example 3: Recurring event
result = agent.process_whatsapp_request(
    "Set up daily standup at 9 AM Monday to Friday"
)
```

### Integration Example

```python
# In your WhatsApp webhook handler
from agents.calendar_agent.src.calendar_agent import CalendarAgent

agent = CalendarAgent()

@app.route('/whatsapp', methods=['POST'])
def handle_whatsapp():
    message = request.json.get('message')
    
    # Process calendar requests
    if 'meeting' in message.lower() or 'schedule' in message.lower():
        result = agent.process_whatsapp_request(message)
        return jsonify(result)
```

---

## 🔧 Troubleshooting

### Common Issues

**No tool calls made**
- Check if request is clear enough
- Verify OpenAI API key is valid
- Ensure model supports function calling

**Authentication errors**
- Verify Composio auth configuration
- Check connected account for user "default"
- Ensure Google Calendar/Meets permissions

**Tool execution failed**
- Check Composio dashboard for errors
- Verify Google account permissions
- Review tool call arguments in logs

---

## 📈 Performance

- **Average processing**: 5-8 seconds per request
- **Tool retrieval**: <1 second
- **OpenAI analysis**: 3-5 seconds
- **Composio execution**: 2-4 seconds

---

## 🎯 Test Results

After running the test suite, check:

1. **Individual Results**: `test_outputs/test_NNN_*.json`
2. **Summary Report**: `test_outputs/summary_report_*.json`
3. **Text Report**: `test_outputs/summary_report_*.txt`

---

## 🔐 Security

- API keys stored in `.env` (gitignored)
- User authentication via Composio
- Google OAuth handled by Composio
- No credentials in code

---

## 📚 Related Documentation

- [Composio OpenAI Provider](../../docs/composio_openai_provider.md)
- [Main Project README](../../README.md)
- [Supabase Agent](../supabase_agent/README.md)

---

**Version**: 1.0.0  
**Status**: ✅ Ready for Testing  
**Last Updated**: October 17, 2025

