# Nichi-In AI Tool Tracker

A modern, fast, and persistent web application to track and manage the AI technology stack used by [Nichi-In](https://nichi.com/). Built with **FastAPI** and **TailwindCSS**, featuring a premium "Glassmorphism" UI.

## 🚀 Features

-   **Dashboard**: View all AI tools in a clean, grid-based layout.
-   **Add Tools**: Easily add new tools via a floating action button (FAB) + Modal.
-   **Edit & Delete**: Manage your tool inventory with full CRUD capabilities.
-   **Categorization**: Organize tools by categories like LLM, SLM, Coding Assistant, etc.
-   **Persistent Data**: All data is saved automatically to `data.json`.
-   **Premium UI**: Dark mode, glassmorphism effects, and responsive design.

## 🛠️ Tech Stack

-   **Backend**: Python, FastAPI
-   **Frontend**: HTML5, Vanilla JavaScript, TailwindCSS (via CDN)
-   **Data Storage**: JSON File (`data.json`)
-   **Server**: Uvicorn

## 📦 Installation

1.  **Clone the repository** (or download the files):
    ```bash
    git clone <repository-url>
    cd ai-tool-tracker
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏃‍♂️ Running Locally

Start the server using Uvicorn:

```bash
python -m uvicorn main:app --reload
```

The application will be available at: **http://127.0.0.1:8000**

## ☁️ Deployment (PythonAnywhere)

This project is configured for deployment on [PythonAnywhere](https://www.pythonanywhere.com/).

1.  **Upload Code**: Upload all files to your PythonAnywhere directory.
2.  **Install Requirements**: Run `pip install -r requirements.txt` in the console.
3.  **WSGI Configuration**:
    Use the `a2wsgi` adapter in your WSGI configuration file:
    ```python
    import sys
    import os
    path = '/home/yourusername/ai-tool-tracker'
    if path not in sys.path:
        sys.path.append(path)
    
    from a2wsgi import ASGIMiddleware
    from main import app
    application = ASGIMiddleware(app)
    ```
4.  **Reload**: Reload the web app from the dashboard.

## 📂 Project Structure

```
ai-tool-tracker/
├── main.py              # FastAPI Backend
├── data.json            # Data Storage
├── requirements.txt     # Python Dependencies
├── README.md            # Documentation
└── templates/
    └── index.html       # Frontend (Single Page App)
```
