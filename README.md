# Universal Multi-Language Compiler

This project consists of a FastAPI backend and a React frontend.

## Prerequisites

- Python 3.8+
- Node.js 16+
- Compilers/Interpreters for supported languages:
    - Python (installed by default)
    - Java (JDK)
    - Node.js
    - **C/C++ Compiler**: You need GCC/G++.
        - **Windows**: Install [MinGW-w64](https://www.mingw-w64.org/downloads/#mingw-builds).
            1. Download and install.
            2. **Crucial**: Add the `bin` folder (e.g., `C:\Program Files\mingw-w64\...\bin`) to your System PATH environment variable.
            3. Verify by running `gcc --version` in a new terminal.
        - **Linux/Mac**: Usually installed via `sudo apt install build-essential` or `xcode-select --install`.

## Backend Setup

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the server:
   ```bash
   python main.py
   ```
   The backend will start at `http://localhost:8000`.

## Frontend Setup

1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```
   The frontend will start at `http://localhost:5173` (or similar).

## Usage

Open your browser and navigate to the frontend URL (usually `http://localhost:5173`). You should see the code editor. Select a language, write some code, and click "Run" to execute it via the backend.
