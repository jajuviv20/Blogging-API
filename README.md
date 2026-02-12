# Blogging App API

A modern and scalable REST API for a blogging platform built with **FastAPI** and Python.

## 📋 Overview

Blogging App API is a backend service that provides comprehensive endpoints for managing users and blog posts. It features a clean architecture with separation of concerns, robust error handling, and interactive API documentation.

## ✨ Features

- **User Management**
  - User registration and authentication
  - User profile management
  - User data persistence

- **Blog Management**
  - Create, read, update, and delete blog posts
  - List all blogs
  - Author tracking for each blog post
  - Timestamps for creation and updates

- **API Documentation**
  - Auto-generated Swagger UI
  - OpenAPI schema support
  - Interactive API exploration

## 🏗️ Project Structure

```
Blogging App API/
├── Blog/
│   ├── api/
│   │   └── endpoints/
│   │       ├── blog/          # Blog-related endpoints
│   │       └── user/          # User-related endpoints
│   ├── core/
│   │   └── db.py              # Database configuration
│   ├── models/
│   │   ├── blog.py            # Blog data model
│   │   └── user.py            # User data model
│   ├── schemas/
│   │   ├── blog.py            # Blog validation schemas
│   │   └── user.py            # User validation schemas
│   ├── utils/
│   │   ├── blog.py            # Blog business logic
│   │   └── user.py            # User business logic
│   └── main.py                # FastAPI application entry point
├── requirements.txt            # Project dependencies
└── README.md                   # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Blogging App API"
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the development server:

```bash
uvicorn Blog.main:app --reload
```

The API will be available at `http://localhost:8000`

**Interactive API Documentation:**
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📚 API Endpoints

### Blog Endpoints

- **GET** `/blog/all` - Retrieve all blog posts
- **POST** `/blog/` - Create a new blog post
- **GET** `/blog/{blog_id}` - Retrieve a specific blog post
- **PUT** `/blog/{blog_id}` - Update a blog post
- **DELETE** `/blog/{blog_id}` - Delete a blog post

### User Endpoints

- User management endpoints are available under the `/user` prefix

### Root Endpoint

- **GET** `/` - Welcome message

## 🏛️ Architecture

### Core Components

- **Models** - Define the data structure for users and blogs
- **Schemas** - Pydantic models for request/response validation
- **Endpoints** - FastAPI routers that handle HTTP requests
- **Utils** - Business logic for blogs and users
- **Database** - Database initialization and connection management

### Technology Stack

- **FastAPI** - Modern web framework for building APIs
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI web server
- **Python** - Core programming language
- **Sqlite** - Database

## 🔧 Development

### Project Dependencies

Key packages include:
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `pydantic` - Data validation
- `python-dotenv` - Environment variable management
- Additional utilities for enhanced functionality

For a complete list, see `requirements.txt`

## 📝 Database

The application uses a database layer initialized through `core.db.init_db()`. The database is set up automatically when the application starts.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any improvements or bug fixes.

## 📄 License

This project is open source and available under the terms specified in the repository.


**Happy Blogging! 📝**
