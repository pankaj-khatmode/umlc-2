# Universal Multi-Language Compiler

## Project Overview

The Universal Multi-Language Compiler is a modern web-based IDE that allows users to write, compile, and execute code in multiple programming languages through a single, unified interface. Built with a React frontend and FastAPI backend, it provides a seamless development experience with real-time code execution and comprehensive output handling.

## Supported Languages

- **Python** (3.x)
- **Java** (OpenJDK)
- **JavaScript** (Node.js)
- **C** (GCC)
- **C++** (G++)

## Key Features

### Core Functionality
- **Multi-Language Support**: Execute code in 5 different programming languages
- **Real-Time Execution**: Fast code compilation and execution with timeout protection
- **Standard Input Support**: Provide input data for interactive programs
- **Comprehensive Output Display**: View stdout, stderr, exit codes, and execution time
- **Error Handling**: Clear error messages for compilation and runtime errors

### User Interface Features
- **Monaco Code Editor**: Professional code editor with syntax highlighting
- **Dark/Light Theme**: Toggle between dark and light modes
- **Execution History**: Track your last 10 code executions with timestamps
- **Copy Output**: One-click copy output to clipboard
- **Code Templates**: Load input/output examples for each language
- **Download Code**: Save your code as language-specific files
- **Modern Animations**: Smooth transitions, hover effects, and button animations

### Developer Experience
- **Automatic Language Detection**: File naming based on public class names (Java)
- **Input Preview**: See what input was used for execution
- **Status Indicators**: Color-coded success/error states
- **Responsive Design**: Clean, modern interface that adapts to different screen sizes

## Technical Architecture

### Frontend (React + Vite)
```
frontend/
├── src/
│   ├── components/
│   │   ├── Editor.jsx          # Monaco code editor wrapper
│   │   ├── LanguageSelector.jsx # Language dropdown
│   │   └── OutputPanel.jsx     # Output display component
│   ├── App.jsx                 # Main application component
│   ├── index.css               # Global styles
│   └── main.jsx                # Application entry point
├── package.json
└── vite.config.js
```

**Key Technologies:**
- React 19.2.0
- Monaco Editor (VS Code editor component)
- Axios (HTTP client)
- Vite (Build tool)

### Backend (FastAPI + Python)
```
backend/
├── executor.py      # Code execution service
├── strategies.py    # Language-specific execution strategies
├── models.py        # Pydantic data models
├── main.py          # FastAPI application
└── requirements.txt # Python dependencies
```

**Key Technologies:**
- FastAPI (Web framework)
- Uvicorn (ASGI server)
- Pydantic (Data validation)
- subprocess (Code execution)

## Architecture Patterns

### Strategy Pattern
Each programming language has its own execution strategy implementing:
- File extension handling
- Compilation steps (if needed)
- Runtime command generation
- Dynamic filename generation (for Java)

### RESTful API
- `POST /execute` - Execute code with input
- `GET /languages` - Get list of supported languages

### Component-Based UI
- Modular React components
- State management with hooks
- Separation of concerns

## Data Flow

1. **User writes code** in Monaco Editor
2. **User provides input** (optional) in stdin textarea
3. **User clicks "Run Code"** button
4. **Frontend sends POST request** to backend with:
   - Language
   - Code
   - Input data
5. **Backend processes request**:
   - Creates temporary directory
   - Writes code to file with appropriate extension
   - Compiles (if needed)
   - Executes with timeout protection
   - Captures stdout, stderr, exit code
   - Cleans up temporary files
6. **Frontend receives response** and displays:
   - Execution output
   - Error messages (if any)
   - Execution time
   - Exit code
7. **History is updated** with execution details

## Security Features

- **Timeout Protection**: 5-second execution limit prevents infinite loops
- **Temporary File Isolation**: Each execution runs in isolated temp directory
- **Automatic Cleanup**: Temp files deleted after execution
- **CORS Configuration**: Controlled cross-origin requests
- **Input Sanitization**: Pydantic models validate all inputs

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- GCC/G++ (for C/C++)
- Java JDK (for Java)

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
```
Server runs on: `http://localhost:8000`

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
UI runs on: `http://localhost:5173`

## API Documentation

### Execute Code
**Endpoint:** `POST /execute`

**Request Body:**
```json
{
  "language": "python",
  "code": "print('Hello, World!')",
  "input_data": ""
}
```

**Response:**
```json
{
  "stdout": "Hello, World!\n",
  "stderr": "",
  "exit_code": 0,
  "execution_time": 0.123,
  "error": null
}
```

### Get Languages
**Endpoint:** `GET /languages`

**Response:**
```json
{
  "languages": [
    {"id": "python", "name": "Python (3.x)"},
    {"id": "java", "name": "Java (OpenJDK)"},
    {"id": "javascript", "name": "JavaScript (Node.js)"},
    {"id": "c", "name": "C (GCC)"},
    {"id": "cpp", "name": "C++ (G++)"}
  ]
}
```

## Future Enhancements

### Planned Features
- Real-time collaborative editing
- Code sharing with unique URLs
- Syntax error highlighting
- Code formatting/beautification
- Multiple file support
- Package/library installation
- Custom execution timeouts
- Code snippets library
- AI-powered code explanation
- Debugging support

### Technical Improvements
- WebSocket support for real-time output
- Docker containerization for better isolation
- Rate limiting and user authentication
- Code execution caching
- Performance metrics dashboard

## Use Cases

1. **Learning & Education**: Students can practice coding in multiple languages
2. **Quick Testing**: Developers can test code snippets without local setup
3. **Code Sharing**: Share executable code examples with others
4. **Interview Practice**: Practice coding problems in various languages
5. **Teaching**: Instructors can demonstrate code execution in real-time

## Performance Characteristics

- **Execution Time**: < 5 seconds (with timeout)
- **Compilation Time**: Varies by language (typically < 2 seconds)
- **Response Time**: < 100ms (excluding execution)
- **Concurrent Users**: Supports multiple simultaneous executions
- **Memory Usage**: Isolated per execution

## Browser Compatibility

- Chrome/Edge (Recommended)
- Firefox
- Safari
- Opera

## License & Credits

This project demonstrates modern web development practices including:
- Full-stack JavaScript/Python development
- RESTful API design
- Component-based architecture
- Responsive UI design
- Security best practices

---

**Version:** 1.0.0  
**Last Updated:** November 2025  
**Status:** Production Ready
