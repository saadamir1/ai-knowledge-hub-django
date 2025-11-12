# 📘 AI Knowledge Hub

A Django REST API application that integrates AWS Bedrock for AI-assisted content understanding, summarization, and retrieval. Upload documents, ask questions, and get intelligent responses powered by AI.

## 🎯 Features

- **Document Management**: Upload PDFs, DOCX, TXT files, or URLs
- **Text Extraction**: Automatic content extraction from various file formats
- **AI-Powered Q&A**: Query documents using natural language (Phase 3+)
- **Semantic Search**: Vector embeddings for context-aware retrieval (Phase 3+)
- **Mock AI Mode**: Cost-free local processing for development
- **AWS Bedrock Integration**: Optional Claude/Titan model integration (Phase 4+)
- **User Authentication**: JWT-based secure authentication
- **File Validation**: Size limits and type restrictions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

```bash
# Clone repository
git clone <repository-url>
cd ai-knowledge-hub-django

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env file with your settings

# Run database migrations
cd backend
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

Server will be available at: `http://127.0.0.1:8000/`

## 📦 Project Structure

```
ai-knowledge-hub-django/
├── backend/
│   ├── apps/
│   │   ├── auth/              # User authentication & JWT
│   │   │   ├── models.py      # Custom User model
│   │   │   ├── serializers.py # Auth serializers
│   │   │   ├── views.py       # Auth endpoints
│   │   │   └── urls.py        # Auth routes
│   │   ├── documents/         # Document management
│   │   │   ├── models.py      # Document model
│   │   │   ├── serializers.py # Document serializers
│   │   │   ├── views.py       # CRUD endpoints
│   │   │   ├── utils.py       # Text extraction utilities
│   │   │   └── urls.py        # Document routes
│   │   └── prompts/           # AI query sessions
│   │       ├── models.py      # Session & Query models
│   │       └── urls.py        # Prompt routes
│   ├── core/                  # Django settings
│   │   ├── settings.py        # Main configuration
│   │   └── urls.py            # Root URL config
│   ├── media/                 # Uploaded files
│   ├── db.sqlite3             # SQLite database
│   └── manage.py              # Django management
├── frontend/                  # Frontend assets (Phase 5)
│   ├── templates/
│   └── static/
├── .env                       # Environment variables
├── .env.example               # Environment template
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🔧 Configuration

### Environment Variables (.env)

```bash
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# AI Configuration
USE_BEDROCK=False              # Set to True for AWS Bedrock

# AWS Bedrock (Optional - Phase 4)
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_REGION=us-east-1
BEDROCK_MODEL=anthropic.claude-v2

# File Upload Settings
MAX_UPLOAD_SIZE=10485760       # 10MB limit
ALLOWED_FILE_TYPES=pdf,txt,docx
```

### AWS Bedrock Setup (Optional)

1. **Enable Bedrock:** Set `USE_BEDROCK=True` in `.env`
2. **AWS Credentials:** Add your AWS credentials to `.env`
3. **Test Connection:** `python manage.py test_bedrock`
4. **Model Access:** Ensure you have access to Claude/Titan models in AWS Console

**Note:** The system automatically falls back to mock AI if Bedrock fails.

## 🔌 API Documentation

### Base URL
```
http://127.0.0.1:8000
```

### Authentication
All protected endpoints require JWT token in header:
```
Authorization: Bearer <access_token>
```

### Response Format
All responses are in JSON format:
```json
{
  "success": true,
  "data": {...},
  "message": "Success message"
}
```

### Error Responses
```json
{
  "error": "Error message",
  "details": {...}
}
```

---

## 📋 API Endpoints

### 🔐 Authentication Endpoints

#### Register User
- **URL:** `/api/auth/register/`
- **Method:** `POST`
- **Auth:** Not required
- **Body:**
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "testpass123",
  "password_confirm": "testpass123",
  "first_name": "Test",
  "last_name": "User"
}
```
- **Response:**
```json
{
  "user": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "role": "user"
  },
  "tokens": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  }
}
```

#### Login User
- **URL:** `/api/auth/login/`
- **Method:** `POST`
- **Auth:** Not required
- **Body:**
```json
{
  "username": "testuser",
  "password": "testpass123"
}
```
- **Response:** Same as register

#### Get User Profile
- **URL:** `/api/auth/profile/`
- **Method:** `GET`
- **Auth:** Required
- **Response:**
```json
{
  "id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "first_name": "Test",
  "last_name": "User",
  "role": "user",
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Refresh Token
- **URL:** `/api/auth/token/refresh/`
- **Method:** `POST`
- **Auth:** Not required
- **Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

---

### 📄 Document Endpoints

#### List Documents
- **URL:** `/api/documents/`
- **Method:** `GET`
- **Auth:** Required
- **Query Params:** `?page=1&page_size=20`
- **Response:**
```json
{
  "count": 25,
  "next": "http://127.0.0.1:8000/api/documents/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "My Document",
      "file_type": "pdf",
      "file": "/media/documents/1/file.pdf",
      "url": null,
      "summary": "Document summary...",
      "file_size": 1024000,
      "file_size_mb": 1.02,
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Upload File
- **URL:** `/api/documents/`
- **Method:** `POST`
- **Auth:** Required
- **Content-Type:** `multipart/form-data`
- **Body (Form Data):**
  - `title`: "My Document"
  - `file_type`: "pdf" | "txt" | "docx"
  - `file`: (file upload)
- **Response:** Single document object

#### Upload from URL
- **URL:** `/api/documents/upload-url/`
- **Method:** `POST`
- **Auth:** Required
- **Body:**
```json
{
  "title": "Wikipedia Article",
  "file_type": "url",
  "url": "https://en.wikipedia.org/wiki/Artificial_intelligence"
}
```

#### Get Document Details
- **URL:** `/api/documents/{id}/`
- **Method:** `GET`
- **Auth:** Required
- **Response:** Single document object

#### Update Document
- **URL:** `/api/documents/{id}/`
- **Method:** `PUT` or `PATCH`
- **Auth:** Required
- **Body:** Form data or JSON with fields to update

#### Delete Document
- **URL:** `/api/documents/{id}/`
- **Method:** `DELETE`
- **Auth:** Required
- **Response:** `204 No Content`

#### Get Document Content
- **URL:** `/api/documents/{id}/content/`
- **Method:** `GET`
- **Auth:** Required
- **Response:**
```json
{
  "id": 1,
  "title": "My Document",
  "content": "Extracted text content from the document...",
  "summary": "AI-generated summary (Phase 3+)"
}
```

---

### 🧠 AI & Prompts Endpoints

#### Ask Question
- **URL:** `/api/ask/`
- **Method:** `POST`
- **Auth:** Required
- **Body:**
```json
{
  "query_text": "What is artificial intelligence?",
  "document_ids": [1, 2],
  "session_id": 1
}
```
- **Response:**
```json
{
  "query": {
    "id": 1,
    "query_text": "What is artificial intelligence?",
    "response_text": "Based on your document...",
    "model_used": "mock-ai",
    "processing_time": 0.75
  },
  "session": {
    "id": 1,
    "title": "AI Discussion",
    "query_count": 1
  }
}
```

#### Summarize Document
- **URL:** `/api/summarize/{id}/`
- **Method:** `POST`
- **Auth:** Required
- **Response:**
```json
{
  "id": 1,
  "title": "My Document",
  "summary": "This document discusses..."
}
```

#### List AI Sessions
- **URL:** `/api/prompts/sessions/`
- **Method:** `GET`
- **Auth:** Required
- **Response:**
```json
[
  {
    "id": 1,
    "title": "AI Discussion",
    "created_at": "2024-01-01T00:00:00Z",
    "query_count": 3
  }
]
```

---

### 📊 Status Codes

- `200` - Success
- `201` - Created
- `204` - No Content (Delete)
- `400` - Bad Request (Validation errors)
- `401` - Unauthorized (Missing/invalid token)
- `403` - Forbidden (Permission denied)
- `404` - Not Found
- `413` - File too large
- `415` - Unsupported file type
- `500` - Server Error

### 🚫 Error Examples

**Validation Error (400):**
```json
{
  "username": ["This field is required."],
  "password": ["This field may not be blank."]
}
```

**Authentication Error (401):**
```json
{
  "detail": "Given token not valid for any token type"
}
```

**File Size Error (400):**
```json
{
  "error": "File too large. Max size: 10.0MB"
}
```

---

## 🧪 Testing Guide

### Using cURL

**1. Register User:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "testpass123", "password_confirm": "testpass123"}'
```

**2. Login:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}'
```

**3. Upload File:**
```bash
curl -X POST http://127.0.0.1:8000/api/documents/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -F "title=Test Document" \
  -F "file_type=txt" \
  -F "file=@/path/to/file.txt"
```

**4. Upload from URL:**
```bash
curl -X POST http://127.0.0.1:8000/api/documents/upload-url/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Wikipedia", "file_type": "url", "url": "https://en.wikipedia.org/wiki/Artificial_intelligence"}'
```

### Using Postman

1. **Set Base URL:** `http://127.0.0.1:8000`
2. **Authentication:** Use Bearer Token with access token
3. **File Upload:** Use form-data with `title`, `file_type`, and `file` fields
4. **Headers:** Add `Authorization: Bearer <your_token>` for protected endpoints

## 🛠️ Supported File Types

- **PDF**: Text extraction using PyPDF2
- **DOCX**: Text extraction using python-docx
- **TXT**: Direct text reading
- **URLs**: Web scraping with BeautifulSoup4

## 📋 Development Progress

- [x] **Phase 1**: Django setup + JWT Authentication
  - Custom User model with roles
  - JWT token authentication
  - User registration/login/profile endpoints
  
- [x] **Phase 2**: Document upload & storage
  - File upload with validation
  - Text extraction from PDF/DOCX/TXT
  - URL content scraping
  - Document CRUD operations
  - User-specific document storage
  
- [x] **Phase 3**: Mock AI processing
  - Document summarization
  - Q&A system with keyword matching
  - Query session management
  - Mock AI responses (no external costs)
  
- [x] **Phase 4**: AWS Bedrock integration
  - Claude/Titan model integration
  - Vector embeddings generation
  - Advanced AI responses
  - Configurable AI backend (mock/real)
  - Automatic fallback to mock AI
  
- [x] **v0.1.0 MVP**: Basic AI Knowledge Hub
  - Core API functionality working
  - Basic Bedrock integration
  - Document upload and Q&A system
  - Ready for advanced features
  
- [ ] **Phase 5**: Basic frontend
  - HTML/JS interface
  - File upload UI
  - Chat interface
  
- [ ] **Phase 6**: Testing & documentation
  - Unit tests
  - API documentation
  - Deployment guide

## 🔍 Troubleshooting

**Common Issues:**

1. **404 on `/api/auth/documents/`**: Use `/api/documents/` instead
2. **File upload fails**: Check file size (<10MB) and type (pdf/txt/docx)
3. **Authentication errors**: Ensure Bearer token is included in headers
4. **Migration errors**: Run `python manage.py migrate` after pulling updates

**Debug Commands:**
```bash
# Check Django setup
python manage.py check

# View database
python manage.py shell
>>> from apps.documents.models import Document
>>> Document.objects.all()

# Create superuser for admin
python manage.py createsuperuser
```

## 🚀 Next Steps

After testing current functionality:
1. Test all authentication endpoints
2. Upload various file types (PDF, DOCX, TXT)
3. Try URL upload with web pages
4. Verify document content extraction
5. Ready for Phase 3: Mock AI processing