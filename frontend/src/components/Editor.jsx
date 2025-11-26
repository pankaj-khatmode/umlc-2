import React from 'react';
import Editor from '@monaco-editor/react';

const CodeEditor = ({ language, code, setCode }) => {
    return (
        <div className="editor-container">
            <Editor
                height="100%"
                language={language === 'c' || language === 'cpp' ? 'cpp' : language}
                value={code}
                theme="vs-dark"
                onChange={(value) => setCode(value)}
                options={{
                    minimap: { enabled: false },
                    fontSize: 14,
                    automaticLayout: true,
                }}
            />
        </div>
    );
};

export default CodeEditor;
