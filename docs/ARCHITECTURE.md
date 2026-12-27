
# OpenSecAI — System Architecture

## 1. Architecture Style

OpenSecAI uses a modular monolith architecture.

Each module has a separate responsibility but initially runs
within one backend application.

## 2. Main Components

### Frontend
- Cross-platform Progressive Web App (PWA)
- User interface
- API communication

### Backend
- Python
- FastAPI
- Application coordination

### Core Modules
- Core: Application foundation
- Agents: Controlled AI agent workflows
- Models: AI model integrations
- Research: Research and analysis
- Security: Authorized cybersecurity learning and testing
- AI Evaluation: AI safety and security evaluation
- DevSecOps: Secure software development workflows
- Safety: Permissions and execution controls

## 3. Data Layer

- SQLite for initial development
- Future support for other databases

## 4. Security Principles

- Human approval for sensitive actions
- No unrestricted command execution
- Authorized security testing only
- Isolated practice environments
- Secure handling of API keys and secrets

## 5. Development Strategy

Start with a lightweight Android development environment.

Build and test the backend first, then integrate the frontend.

Keep modules independent so the platform can evolve over time.
