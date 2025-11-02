# 📘 AI Knowledge Hub

A Django REST API application that integrates AWS Bedrock for AI-assisted content understanding, summarization, and retrieval.

## 🎯 Features

- **Document Management**: Upload PDFs, text files, or URLs
- **AI-Powered Q&A**: Query documents using natural language
- **Semantic Search**: Vector embeddings for context-aware retrieval
- **Mock AI Mode**: Cost-free local processing for development
- **AWS Bedrock Integration**: Optional Claude/Titan model integration

## 🚀 Quick Start

```bash
# Clone and setup
git clone <repository-url>
cd ai-knowledge-hub-django

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

## 📦 Project Structure

```
ai_knowledge_hub/
├── backend/
│   ├── apps/
│   │   ├── auth/          # User authentication
│   │   ├── documents/     # Document management
│   │   └── prompts/       # AI query sessions
│   ├── core/              # Core settings and utilities
│   └── manage.py
├── frontend/              # Basic HTML interface
└── requirements.txt
```

## 🔧 Configuration

Set `USE_BEDROCK=False` in `.env` for mock AI mode (cost-free).
Set `USE_BEDROCK=True` and configure AWS credentials for Bedrock integration.

## 📋 Development Progress

- [x] Phase 1: Django setup + Auth
- [x] Phase 2: Document upload & storage
- [ ] Phase 3: Mock AI processing
- [ ] Phase 4: AWS Bedrock integration
- [ ] Phase 5: Basic frontend
- [ ] Phase 6: Testing & documentation