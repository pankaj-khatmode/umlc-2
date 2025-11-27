import React, { useState } from 'react';
import axios from 'axios';
import CodeEditor from './components/Editor';
import LanguageSelector from './components/LanguageSelector';
import OutputPanel from './components/OutputPanel';
import './App.css';

const defaultCode = {
  python: 'print("Hello, World!")',
  java: 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, World!");\n    }\n}',
  javascript: 'console.log("Hello, World!");',
  c: '#include <stdio.h>\n\nint main() {\n    printf("Hello, World!\\n");\n    return 0;\n}',
  cpp: '#include <iostream>\n\nint main() {\n    std::cout << "Hello, World!" << std::endl;\n    return 0;\n}'
};

function App() {
  const [language, setLanguage] = useState('python');
  const [code, setCode] = useState(defaultCode['python']);
  const [output, setOutput] = useState(null);
  const [loading, setLoading] = useState(false);
  const [inputData, setInputData] = useState('');
  const [history, setHistory] = useState([]);
  const [showHistory, setShowHistory] = useState(false);
  const [aiResponse, setAiResponse] = useState(null);
  const [aiLoading, setAiLoading] = useState(false);
  const [showAiPanel, setShowAiPanel] = useState(false);

  const handleLanguageChange = (newLang) => {
    setLanguage(newLang);
    setCode(defaultCode[newLang]);
    setOutput(null);
  };

  const handleRun = async () => {
    setLoading(true);
    setOutput(null);
    try {
      const response = await axios.post('http://localhost:8000/execute', {
        language,
        code,
        input_data: inputData
      });
      setOutput(response.data);

      // Add to history
      const historyItem = {
        id: Date.now(),
        language,
        code: code.substring(0, 50) + '...',
        timestamp: new Date().toLocaleTimeString(),
        exitCode: response.data.exit_code,
        output: response.data
      };
      setHistory(prev => [historyItem, ...prev].slice(0, 10)); // Keep last 10
    } catch (error) {
      setOutput({
        exit_code: 1,
        stdout: "",
        stderr: "Failed to connect to backend",
        error: error.message
      });
    } finally {
      setLoading(false);
    }
  };

  const [theme, setTheme] = useState('dark');

  const toggleTheme = () => {
    const newTheme = theme === 'dark' ? 'light' : 'dark';
    setTheme(newTheme);
    document.documentElement.setAttribute('data-theme', newTheme);
  };

  const handleDownload = () => {
    const element = document.createElement("a");
    const file = new Blob([code], { type: 'text/plain' });
    element.href = URL.createObjectURL(file);
    // Map language to extension
    const extensions = { python: 'py', java: 'java', javascript: 'js', c: 'c', cpp: 'cpp' };
    element.download = `main.${extensions[language] || 'txt'}`;
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  const handleExplain = async () => {
    setAiLoading(true);
    setShowAiPanel(true);
    setAiResponse(null);
    try {
      const response = await axios.post('http://localhost:8000/ai/explain', {
        code,
        language
      });
      setAiResponse({ type: 'explain', content: response.data.explanation });
    } catch (error) {
      setAiResponse({ type: 'error', content: 'Failed to get AI response' });
    } finally {
      setAiLoading(false);
    }
  };

  const handleOptimize = async () => {
    setAiLoading(true);
    setShowAiPanel(true);
    setAiResponse(null);
    try {
      const response = await axios.post('http://localhost:8000/ai/optimize', {
        code,
        language
      });
      setAiResponse({ type: 'optimize', content: response.data.optimization });
    } catch (error) {
      setAiResponse({ type: 'error', content: 'Failed to get AI response' });
    } finally {
      setAiLoading(false);
    }
  };

  const handleFixBugs = async () => {
    setAiLoading(true);
    setShowAiPanel(true);
    setAiResponse(null);
    try {
      const response = await axios.post('http://localhost:8000/ai/fix-bugs', {
        code,
        language
      });
      setAiResponse({ type: 'fix-bugs', content: response.data.bugs });
    } catch (error) {
      setAiResponse({ type: 'error', content: 'Failed to get AI response' });
    } finally {
      setAiLoading(false);
    }
  };

  const handleCopyOutput = () => {
    if (output && output.stdout) {
      navigator.clipboard.writeText(output.stdout);
      alert('Output copied to clipboard!');
    }
  };

  const loadTemplate = (lang) => {
    const templates = {
      python: '# Input example\nn = int(input("Enter a number: "))\nprint(f"You entered: {n}")',
      java: 'import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        System.out.print("Enter a number: ");\n        int n = sc.nextInt();\n        System.out.println("You entered: " + n);\n    }\n}',
      javascript: 'const readline = require("readline");\nconst rl = readline.createInterface({\n  input: process.stdin,\n  output: process.stdout\n});\n\nrl.question("Enter a number: ", (n) => {\n  console.log(`You entered: ${n}`);\n  rl.close();\n});',
      c: '#include <stdio.h>\n\nint main() {\n    int n;\n    printf("Enter a number: ");\n    scanf("%d", &n);\n    printf("You entered: %d\\n", n);\n    return 0;\n}',
      cpp: '#include <iostream>\nusing namespace std;\n\nint main() {\n    int n;\n    cout << "Enter a number: ";\n    cin >> n;\n    cout << "You entered: " << n << endl;\n    return 0;\n}'
    };
    setCode(templates[lang] || defaultCode[lang]);
  };

  return (
    <div className={`app-container ${theme}`}>
      <header className="app-header">
        <h1>Universal Compiler</h1>
        <div className="controls">
          <button onClick={toggleTheme} className="icon-button" title="Toggle Theme">
            {theme === 'dark' ? '☀️' : '🌙'}
          </button>
          <button onClick={() => setShowHistory(!showHistory)} className="icon-button" title="Execution History">
            📜
          </button>
          <button onClick={() => loadTemplate(language)} className="icon-button" title="Load Input Template">
            📝
          </button>
          <button onClick={handleDownload} className="icon-button" title="Download Code">
            ⬇️
          </button>
          <div className="ai-dropdown">
            <button className="icon-button ai-button" title="AI Assistant">
              🤖 AI
            </button>
            <div className="ai-dropdown-content">
              <button onClick={handleExplain}>💡 Explain Code</button>
              <button onClick={handleOptimize}>⚡ Optimize</button>
              <button onClick={handleFixBugs}>🐛 Find Bugs</button>
            </div>
          </div>
          <LanguageSelector language={language} setLanguage={handleLanguageChange} />
          <button className="run-button" onClick={handleRun} disabled={loading}>
            {loading ? 'Running...' : 'Run Code'}
          </button>
        </div>
      </header>

      <div className="main-content">
        <div className="editor-pane">
          <CodeEditor language={language} code={code} setCode={setCode} />
        </div>

        <div className="output-pane">
          <div className="input-section">
            <label>Standard Input (stdin):</label>
            <textarea
              value={inputData}
              onChange={(e) => setInputData(e.target.value)}
              placeholder="Enter input for your program here..."
            />
          </div>
          <div className="output-section">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <label>Output:</label>
              {output && (
                <button onClick={handleCopyOutput} className="copy-button" title="Copy Output">
                  📋 Copy
                </button>
              )}
            </div>
            <OutputPanel output={output} loading={loading} inputData={inputData} />
          </div>
        </div>

        {showHistory && (
          <div className="history-panel">
            <div className="history-header">
              <h3>Execution History</h3>
              <button onClick={() => setShowHistory(false)} className="close-button">✕</button>
            </div>
            <div className="history-list">
              {history.length === 0 ? (
                <p className="empty-history">No execution history yet</p>
              ) : (
                history.map(item => (
                  <div key={item.id} className="history-item" onClick={() => setOutput(item.output)}>
                    <div className="history-item-header">
                      <span className="history-language">{item.language}</span>
                      <span className="history-time">{item.timestamp}</span>
                    </div>
                    <div className="history-code">{item.code}</div>
                    <div className={`history-status ${item.exitCode === 0 ? 'success' : 'error'}`}>
                      Exit: {item.exitCode}
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        )}

        {showAiPanel && (
          <div className="ai-panel">
            <div className="ai-header">
              <h3>🤖 AI Assistant</h3>
              <button onClick={() => setShowAiPanel(false)} className="close-button">✕</button>
            </div>
            <div className="ai-content">
              {aiLoading ? (
                <div className="ai-loading">
                  <div className="spinner"></div>
                  <p>AI is analyzing your code...</p>
                </div>
              ) : aiResponse ? (
                <div className="ai-response">
                  <div className="ai-response-header">
                    {aiResponse.type === 'explain' && '💡 Code Explanation'}
                    {aiResponse.type === 'optimize' && '⚡ Optimization Suggestions'}
                    {aiResponse.type === 'fix-bugs' && '🐛 Bug Analysis'}
                  </div>
                  <div className="ai-response-content">
                    <pre>{aiResponse.content}</pre>
                  </div>
                </div>
              ) : (
                <p className="ai-empty">Select an AI feature from the dropdown menu</p>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
