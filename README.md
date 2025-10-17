# 🤖 Multi-Agent System - WhatsApp Automation Platform

> **Professional automation agents powered by Composio & OpenAI for WhatsApp message processing**

[![Agents](https://img.shields.io/badge/Agents-2-blue)]()
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)]()
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--5-412991)]()
[![Composio](https://img.shields.io/badge/Composio-Integrated-orange)]()

---

## 📋 Overview

This platform contains **two intelligent agents** that process WhatsApp messages and automate different tasks:

### 🗄️ **Supabase Agent**
Processes WhatsApp messages and automatically inserts them into a Supabase database.
- **Purpose**: Database logging and message storage
- **Tools**: `SUPABASE_BETA_RUN_SQL_QUERY`
- **Status**: ✅ Tested & Verified (10/10 tests passed)

### 📅 **Calendar Agent**
Processes WhatsApp messages and manages Google Calendar events and Google Meet meetings.
- **Purpose**: Calendar management and meeting scheduling
- **Toolkits**: `GOOGLECALENDAR`, `GOOGLEMEETS`
- **Status**: ✅ Ready for Testing

---

## 📁 Project Structure

```
ZapierTest/
│
├── agents/                           # Multi-Agent System
│   │
│   ├── supabase_agent/              # Database Agent
│   │   ├── src/
│   │   │   ├── __init__.py
│   │   │   └── supabase_agent.py
│   │   ├── scripts/
│   │   │   ├── check_setup.py
│   │   │   ├── test_supabase_agent.py
│   │   │   └── verify_database.py
│   │   ├── examples/
│   │   │   ├── basic_usage.py
│   │   │   └── batch_processing.py
│   │   ├── test_outputs/            # Supabase test results
│   │   └── README.md
│   │
│   └── calendar_agent/              # Calendar Agent
│       ├── src/
│       │   ├── __init__.py
│       │   └── calendar_agent.py
│       ├── scripts/
│       │   ├── check_setup.py
│       │   └── test_calendar_agent.py
│       ├── examples/
│       │   └── basic_usage.py
│       ├── test_outputs/            # Calendar test results
│       └── README.md
│
├── docs/                            # Shared Documentation
│   ├── START_HERE.md
│   ├── README.md
│   ├── USAGE_GUIDE.md
│   ├── FINAL_REPORT.md
│   ├── PROJECT_SUMMARY.md
│   └── composio_openai_provider.md
│
├── config/                          # Configuration
│   └── env_example.txt
│
├── .env                             # API Keys (not in git)
├── .gitignore
├── requirements.txt
├── README.md                        # This file
└── PROJECT_STRUCTURE.md
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp config/env_example.txt .env
# Edit .env with your API keys
```

### 2. Supabase Agent

```bash
# Check setup
python agents/supabase_agent/scripts/check_setup.py

# Run tests
python agents/supabase_agent/scripts/test_supabase_agent.py

# Try example
python agents/supabase_agent/examples/basic_usage.py
```

### 3. Calendar Agent

```bash
# Check setup
python agents/calendar_agent/scripts/check_setup.py

# Run tests
python agents/calendar_agent/scripts/test_calendar_agent.py

# Try example
python agents/calendar_agent/examples/basic_usage.py
```

---

## 📖 Agent Documentation

### Supabase Agent

**Purpose**: Store WhatsApp messages in Supabase database

**Input**: JSON with message data
```json
{
  "message_id": "wa_12345",
  "timestamp": "2025-10-17T14:30:00Z",
  "message": "Hello from WhatsApp!"
}
```

**Usage**:
```python
from agents.supabase_agent.src.supabase_agent import SupabaseAgent

agent = SupabaseAgent()
result = agent.process_whatsapp_message({
    "message_id": "wa_001",
    "timestamp": "2025-10-17T10:00:00Z",
    "message": "Test message"
})
```

**Details**: [Supabase Agent README](agents/supabase_agent/README.md)

---

### Calendar Agent

**Purpose**: Manage Google Calendar & Meets via WhatsApp

**Input**: Natural language request string
```
"Schedule a meeting tomorrow at 2 PM with Google Meet link"
```

**Usage**:
```python
from agents.calendar_agent.src.calendar_agent import CalendarAgent

agent = CalendarAgent()
result = agent.process_whatsapp_request(
    "Create a team standup meeting tomorrow at 10 AM"
)
```

**Details**: [Calendar Agent README](agents/calendar_agent/README.md)

---

## ⚙️ Configuration

### Environment Variables

Required for both agents:

```bash
# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Composio API Key
COMPOSIO_API_KEY=your_composio_api_key_here
```

### Agent Configurations

| Agent | User ID | Model | Tools/Toolkits |
|-------|---------|-------|----------------|
| Supabase | `default` | `gpt-5` | `SUPABASE_BETA_RUN_SQL_QUERY` |
| Calendar | `default` | `gpt-5` | `GOOGLECALENDAR`, `GOOGLEMEETS` |

### Composio Setup

Before using either agent:

1. Go to [Composio Dashboard](https://app.composio.dev)
2. Create auth configurations for required services:
   - Supabase (for Supabase Agent)
   - Google Calendar (for Calendar Agent)
   - Google Meets (for Calendar Agent)
3. Set up connected account for user "default"
4. Verify connections are active

---

## 🧪 Testing

### Supabase Agent Tests

```bash
# Run 10 comprehensive tests
python agents/supabase_agent/scripts/test_supabase_agent.py

# Verify database entries
python agents/supabase_agent/scripts/verify_database.py

# View results
cat agents/supabase_agent/test_outputs/summary_report_*.txt
```

**Test Results**: ✅ 10/10 tests passed, 100% database verification

---

### Calendar Agent Tests

```bash
# Run 10 calendar tests
python agents/calendar_agent/scripts/test_calendar_agent.py

# View results
cat agents/calendar_agent/test_outputs/summary_report_*.txt
```

**Test Coverage**:
- Create events
- Google Meet integration
- List events
- Recurring meetings
- All-day events
- Multiple attendees
- Find free time

---

## 🏗️ Architecture

### System Overview

```
WhatsApp Messages
        ↓
   Agent Router
        ↓
    ┌───┴───┐
    │       │
Supabase  Calendar
 Agent     Agent
    │       │
    └───┬───┘
        ↓
  Composio OpenAI Provider
        ↓
    OpenAI GPT-5
        ↓
   Tool Execution
        ↓
  External Services
  (Supabase/Google)
```

### How It Works

1. **Input Processing**: WhatsApp message received
2. **Agent Selection**: Route to appropriate agent based on content
3. **Tool Retrieval**: Agent gets tools from Composio
4. **OpenAI Analysis**: GPT-5 understands intent and selects actions
5. **Execution**: Composio executes the actual API calls
6. **Results**: Confirmation and data returned

---

## 💡 Usage Examples

### Supabase Agent

```python
from agents.supabase_agent.src.supabase_agent import SupabaseAgent

agent = SupabaseAgent()

# Store a message
message = {
    "message_id": "wa_12345",
    "timestamp": "2025-10-17T14:30:00Z",
    "message": "Important customer inquiry"
}

result = agent.process_whatsapp_message(message)
print(f"Stored in database with ID: {result['composio_result'][0]['data']['details'][0]['id']}")
```

### Calendar Agent

```python
from agents.calendar_agent.src.calendar_agent import CalendarAgent

agent = CalendarAgent()

# Schedule a meeting
result = agent.process_whatsapp_request(
    "Schedule project review next Monday at 2 PM for 2 hours with team@company.com"
)

# List events
result = agent.process_whatsapp_request(
    "What's on my calendar for tomorrow?"
)

# Create recurring meeting
result = agent.process_whatsapp_request(
    "Set up weekly team standup every Monday at 9 AM"
)
```

---

## 🔄 Integration

### Webhook Handler Example

```python
from flask import Flask, request, jsonify
from agents.supabase_agent.src.supabase_agent import SupabaseAgent
from agents.calendar_agent.src.calendar_agent import CalendarAgent

app = Flask(__name__)

supabase_agent = SupabaseAgent()
calendar_agent = CalendarAgent()

@app.route('/whatsapp', methods=['POST'])
def handle_whatsapp():
    data = request.json
    message = data.get('message', '').lower()
    
    # Route to appropriate agent
    if 'meeting' in message or 'schedule' in message or 'calendar' in message:
        # Use Calendar Agent
        result = calendar_agent.process_whatsapp_request(data['message'])
    else:
        # Log to Supabase
        result = supabase_agent.process_whatsapp_message({
            "message_id": data.get('id'),
            "timestamp": data.get('timestamp'),
            "message": data.get('message')
        })
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(port=5000)
```

---

## 📊 Test Results

### Supabase Agent

| Metric | Result |
|--------|--------|
| Total Tests | 10 |
| Passed | 10 ✅ |
| Failed | 0 |
| Success Rate | 100% |
| Database Verified | 10/10 ✅ |

### Calendar Agent

| Metric | Status |
|--------|--------|
| Total Tests | 10 |
| Test Cases | Created ✅ |
| Ready for Testing | Yes ✅ |

---

## 🔧 Development

### Adding New Agents

1. Create new directory in `agents/`
2. Follow the structure of existing agents:
   - `src/` for core code
   - `scripts/` for utilities
   - `examples/` for demos
   - `test_outputs/` for results
3. Update main README.md

### Testing Guidelines

- Write comprehensive test suites
- Save all test outputs
- Include various message types
- Verify actual execution (not simulation)

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [README.md](README.md) | This file - project overview |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Directory organization |
| [docs/START_HERE.md](docs/START_HERE.md) | Quick start guide |
| [docs/USAGE_GUIDE.md](docs/USAGE_GUIDE.md) | Detailed instructions |
| [docs/composio_openai_provider.md](docs/composio_openai_provider.md) | Composio reference |
| [agents/supabase_agent/README.md](agents/supabase_agent/README.md) | Supabase Agent docs |
| [agents/calendar_agent/README.md](agents/calendar_agent/README.md) | Calendar Agent docs |

---

## 🎯 Features

### Supabase Agent
- ✅ Message logging
- ✅ Database insertion
- ✅ SQL query generation
- ✅ Timestamp preservation
- ✅ Batch processing support

### Calendar Agent
- ✅ Event creation
- ✅ Google Meet integration
- ✅ Event listing
- ✅ Recurring meetings
- ✅ Multi-attendee support
- ✅ Free time finding
- ✅ Natural language processing

---

## 🔐 Security

- API keys in `.env` (gitignored)
- No credentials in code
- OAuth handled by Composio
- Secure tool execution
- Input validation

---

## 📈 Performance

| Agent | Avg Processing Time |
|-------|---------------------|
| Supabase | 6-7 seconds |
| Calendar | 5-8 seconds |

### Breakdown
- Tool retrieval: <1 second
- OpenAI processing: 3-5 seconds
- Composio execution: 2-4 seconds

---

## 🚦 Status

| Component | Status |
|-----------|--------|
| Supabase Agent | ✅ Production Ready |
| Calendar Agent | ✅ Ready for Testing |
| Documentation | ✅ Complete |
| Test Suites | ✅ Implemented |
| Organization | ✅ Professional |

---

## 📞 Support

### Quick Links
- [Composio Dashboard](https://app.composio.dev)
- [OpenAI Platform](https://platform.openai.com)
- [Supabase Dashboard](https://supabase.com/dashboard)

### Resources
- Check agent-specific READMEs
- Review test outputs
- Read documentation in `docs/`
- Run `check_setup.py` scripts

---

## 🎉 Getting Started

1. **Read** this README
2. **Install** dependencies: `pip install -r requirements.txt`
3. **Configure** environment: Copy and edit `.env`
4. **Test** Supabase Agent: `python agents/supabase_agent/scripts/test_supabase_agent.py`
5. **Test** Calendar Agent: `python agents/calendar_agent/scripts/test_calendar_agent.py`
6. **Integrate** into your application

---

**Project**: Multi-Agent WhatsApp Automation Platform  
**Version**: 1.0.0  
**Agents**: 2 (Supabase, Calendar)  
**Status**: ✅ Production Ready  
**Last Updated**: October 17, 2025
