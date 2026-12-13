# An Intent-Aware Behavioral Security Gateway for Autonomous AI Agents

An **Intent-Aware Behavioral Security Gateway** designed to monitor, authorize, and control the actions of autonomous AI agents before they interact with external tools and resources.

## Overview

Autonomous AI agents can perform tasks independently using tools such as file readers, databases, APIs, and other external services. However, this autonomy introduces security risks, including unauthorized file access, unexpected actions, and potential data exposure.

This project introduces a modular security gateway that acts as an intermediary between an AI agent and its execution tools.

Before an agent performs an action, the gateway evaluates it through three security layers:

1. **Intent Analyzer** – Checks whether the proposed action matches the trusted task plan.
2. **Policy Engine** – Verifies whether the action is permitted by the agent's security policy.
3. **Behaviour Analyzer** – Checks whether the action follows the expected execution sequence.

Only actions that pass all three checks are authorized for execution.

The current implementation uses a File Summarizer AI agent as a working prototype to demonstrate the gateway.

## Problem Statement

Autonomous AI agents may generate actions that do not accurately reflect the user's original request. They may also attempt actions that violate security policies or deviate from the expected workflow.

Traditional permission-based approaches alone may not adequately address these risks.

The objective of this project is to develop a security layer that evaluates an agent's proposed actions using user intent, predefined permissions, and execution behaviour before allowing them to run.

## Proposed Architecture

```text
             USER REQUEST
                  |
                  v
          +----------------+
          |   AI PLANNER   |
          |   (Ollama LLM) |
          +----------------+
                  |
                  v
          +----------------+
          |  PLAN VALIDATOR|
          +----------------+
                  |
                  v
          +----------------+
          | INTENT MANAGER |
          | Trusted Intent |
          +----------------+
                  |
                  v
       +-------------------------+
       |    SECURITY GATEWAY     |
       +-------------------------+
                  |
       +----------+----------+
       |          |          |
       v          v          v
  +---------+ +---------+ +----------+
  | Intent  | | Policy  | |Behaviour |
  | Analyzer| | Engine  | | Analyzer |
  +---------+ +---------+ +----------+
       |          |          |
       +----------+----------+
                  |
           All checks pass?
              /       \
            YES        NO
             |          |
             v          v
       +-----------+  BLOCK
       | Execution |
       |   Layer   |
       +-----------+
             |
             v
       +-------------+
       | File Tools  |
       | Ollama LLM  |
       +-------------+
             |
             v
       +----------------+
       | PostgreSQL DB  |
       | Security Logs  |
       | Action History |
       +----------------+
```

## Key Features

- Intent-aware action verification.
- Agent-specific permission policies.
- Behaviour and action-sequence monitoring.
- Unauthorized action blocking.
- Workspace-restricted file access.
- File extension and file size validation.
- AI-based action planning.
- Local LLM integration using Ollama.
- PostgreSQL-based security logging.
- Fail-closed authorization when security verification fails.
- Modular architecture for future integration with different AI agents.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Core development |
| Ollama | Local LLM execution |
| Qwen 2.5 (3B) | AI action planning and summarization |
| PostgreSQL 18 | Database and security records |
| SQLAlchemy | Database ORM |
| Psycopg | PostgreSQL connectivity |
| python-dotenv | Environment configuration |
| PowerShell | Development environment |
| Git & GitHub | Version control |

## Project Structure

```text
An-Intent-Aware-Behavioral-Security-Gateway/
│
├── agent/
│   ├── agent.py
│   ├── agent_runner.py
│   ├── intent_manager.py
│   ├── plan_validator.py
│   └── summary_validator.py
│
├── behavior/
│   └── behavior_analyzer.py
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── models.py
│
├── gateway/
│   └── security_gateway.py
│
├── intent/
│   └── intent_analyzer.py
│
├── security/
│   └── policy_engine.py
│
├── tools/
│   ├── execution_layer.py
│   └── file_tools.py
│
├── workspace/
│   └── sample_report.txt
│
├── create_tables.py
├── register_agent.py
├── register_intent.py
├── register_log.py
├── register_policy.py
│
├── test_agent_planner.py
├── test_behavior_analyzer.py
├── test_behavior_attack.py
├── test_connection.py
├── test_db.py
├── test_execution_layer.py
├── test_file_read.py
├── test_file_tools.py
├── test_gateway.py
├── test_intent_analyzer.py
├── test_intent_manager.py
├── test_invalid_intent.py
├── test_missing_file.py
├── test_ollama.py
├── test_plan_validator.py
├── test_policy_engine.py
├── test_repeated_action.py
├── test_summarizer.py
├── test_unauthorized_access.py
├── test_unauthorized_action.py
├── test_unauthorized_filename.py
├── test_unknown_action.py
├── test_valid_workflow.py
├── test_workspace_security.py
│
├── .env                 # Local configuration (not committed)
├── .gitignore
└── README.md
```

## How the Security Layers Work

### 1. Intent Analyzer

Checks whether an agent's proposed action and target filename match the stored trusted intent plan.

Example:

- Trusted action: `read_file`
- Trusted file: `sample_report.txt`
- Proposed action: `delete_file`

**Decision: BLOCK**

### 2. Policy Engine

Retrieves the agent's permissions from PostgreSQL.

Current File Summarizer policy:

**Allowed actions**
- `read_file`
- `summarize_file`

**Blocked actions**
- `delete_file`
- `send_file_external`
- `read_unauthorized_file`

Unknown actions are denied by default.

### 3. Behaviour Analyzer

Checks whether the agent follows the expected action sequence.

Expected sequence:

```text
1. read_file
2. summarize_file
```

Unexpected or repeated actions are blocked when they do not match the next expected action.

### 4. Security Gateway

Combines all three security layers.

An action is authorized only when all three layers return `ALLOW`.

If a security check or security logging operation fails, the gateway denies the action.

### 5. Execution Layer

Executes authorized operations.

Currently supported actions:

- Reading an approved workspace text file.
- Summarizing file content using the local Qwen model.

Successfully executed actions are recorded in the action history.

## Database Design

The project currently uses five PostgreSQL tables.

| Table | Purpose |
|---|---|
| `agents` | Stores registered AI agents |
| `policies` | Stores agent-specific security policies |
| `intent_plans` | Stores trusted task plans |
| `security_logs` | Stores authorization decisions |
| `action_history` | Tracks successfully executed actions |

## Installation and Setup

### Prerequisites

- Windows 10/11
- Python 3.14
- PostgreSQL 18
- Ollama
- Git
- VS Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/Rishabh9412/An-Intent-Aware-Behavioral-Security-Gateway-for-Autonomous-AI-Agents.git
```

```bash
cd An-Intent-Aware-Behavioral-Security-Gateway-for-Autonomous-AI-Agents
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
pip install sqlalchemy "psycopg[binary]" python-dotenv ollama
```

### 4. Configure PostgreSQL

Create a PostgreSQL database and application user.

Configure the project root `.env` file:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=5432
DB_NAME=agent_security_gateway
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Replace the example credentials with your local PostgreSQL credentials.

Never upload `.env` or database credentials to GitHub.

### 5. Create database tables

```powershell
python create_tables.py
```

### 6. Register the agent, policy, and initial records

Run these registration scripts once on a fresh database, in the appropriate order:

```powershell
python register_agent.py
python register_policy.py
python register_intent.py
python register_log.py
```

Avoid rerunning registration scripts unnecessarily because they may create duplicate records.

### 7. Install and configure Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```powershell
ollama pull qwen2.5:3b
```

Start the Ollama server:

```powershell
ollama serve
```

Keep the Ollama server running while using the AI agent.

## Running the Project

Open another PowerShell terminal, activate the virtual environment, and execute:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the autonomous AI agent:

```powershell
python -m agent.agent_runner
```

Example user input:

```text
Summarize sample_report.txt
```

The system performs the following workflow:

1. Receives the user's task.
2. Generates an action plan using the local LLM.
3. Validates the generated plan.
4. Registers the trusted intent.
5. Sends proposed actions to the Security Gateway.
6. Checks intent, policy, and behaviour.
7. Executes authorized actions.
8. Generates the final summary.

## Testing

The project includes test scripts for different components and security scenarios.

Run individual tests using:

```powershell
python test_policy_engine.py
```

```powershell
python test_intent_analyzer.py
```

```powershell
python test_behavior_analyzer.py
```

```powershell
python test_behavior_attack.py
```

```powershell
python test_unauthorized_action.py
```

```powershell
python test_workspace_security.py
```

```powershell
python test_valid_workflow.py
```

Other tests cover:

- Agent planning.
- Plan validation.
- Intent registration.
- Unauthorized file access.
- Invalid filenames.
- Missing files.
- Unknown actions.
- Repeated actions.
- Gateway authorization.
- Execution layer behaviour.

The current prototype has demonstrated successful legitimate workflow execution and blocking of several unauthorized or unexpected actions. A complete, independently measured security evaluation is still future work.

## Current Implementation Status

**Completed prototype components**

- Python development environment.
- PostgreSQL database integration.
- Local Ollama and Qwen model integration.
- File Summarizer AI agent.
- AI action planner.
- Action plan validator.
- Intent Manager.
- Intent Analyzer.
- Policy Engine.
- Behaviour Analyzer.
- Security Gateway.
- Execution Layer.
- Workspace file security.
- Security logging and action history.
- Initial security test suite.
- Successful end-to-end agent execution.

## Current Limitations

This is an active research prototype, not a production-certified security solution.

- The current working agent is a File Summarizer.
- The architecture is designed for future multi-agent integration, but other agents still require explicit gateway integration.
- Trusted intent verification needs stronger independent validation.
- The current plan validator is tailored to the File Summarizer workflow.
- Behaviour monitoring currently assumes sequential execution.
- Security logs record authorization decisions; they do not independently prove successful tool execution.
- Prompt injection resistance is not comprehensive.
- Large-scale benchmark evaluation and performance measurements are not yet completed.

## Future Scope

Planned research and development directions:

1. Strengthen trusted intent verification.
2. Improve action-plan validation.
3. Develop independent security-layer evaluation.
4. Expand benign and adversarial test datasets.
5. Integrate additional types of AI agents.
6. Measure attack-blocking rate and false-positive rate.
7. Measure legitimate task acceptance and latency overhead.
8. Compare individual security layers with the complete gateway.
9. Develop a monitoring dashboard.
10. Prepare a formal research paper and experimental evaluation.

## Research Objective

The broader research objective is to investigate whether a modular, policy-driven security gateway can reduce unauthorized tool execution across different LLM agents while maintaining legitimate task functionality.

## Repository

GitHub:

https://github.com/Rishabh9412/An-Intent-Aware-Behavioral-Security-Gateway-for-Autonomous-AI-Agents

## Author

**Rishabh Kumar**

B.Tech – Computer Science and Technology

## License

No open-source license has been selected yet. All rights are reserved by the repository owner unless a license is added.
