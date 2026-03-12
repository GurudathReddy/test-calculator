# FastAPI Calculator App

A modern web calculator built with FastAPI for the backend and a simple, responsive UI served from static files.

## Features
- Modern calculator UI (HTML/CSS/JS)
- FastAPI backend with `/api/calc` endpoint for evaluating expressions
- Results returned as JSON
- Static files served from `/static/`

## Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/GurudathReddy/test-calculator.git
   cd test-calculator
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or manually:
   pip install fastapi uvicorn[standard] pydantic
   ```

### Running the App
Start the FastAPI server:
```bash
uvicorn main:app --reload
```

Open your browser and go to [http://127.0.0.1:8000](http://127.0.0.1:8000) to use the calculator.

## API
- **POST** `/api/calc`
  - Request JSON: `{ "expression": "1+2*3" }`
  - Response JSON: `{ "result": 7 }` or `{ "error": "Invalid expression." }`

## Project Structure
```
main.py           # FastAPI backend
static/
  index.html      # Calculator UI
  style.css       # Styles
  app.js          # Frontend logic
```

## License
MIT
