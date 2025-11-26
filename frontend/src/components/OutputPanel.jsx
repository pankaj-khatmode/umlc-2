import React from 'react';

const OutputPanel = ({ output, loading, inputData }) => {
    if (loading) {
        return <div className="output-panel loading">Running...</div>;
    }

    if (!output) {
        return <div className="output-panel placeholder">Run code to see output</div>;
    }

    return (
        <div className={`output-panel ${output.exit_code !== 0 ? 'error' : ''}`}>
            <div className="output-header">
                <span>Exit Code: {output.exit_code}</span>
                <span>Time: {output.execution_time?.toFixed(3)}s</span>
            </div>

            {inputData && (
                <div className="input-preview">
                    <strong>Input Used:</strong>
                    <pre>{inputData}</pre>
                </div>
            )}

            <div className="output-content">
                <pre className="stdout">{output.stdout}</pre>
                {output.stderr && (
                    <div className="stderr">
                        <strong>Error:</strong>
                        <pre>{output.stderr}</pre>
                    </div>
                )}
                {output.error && (
                    <div className="system-error">
                        <strong>System Error:</strong> {output.error}
                    </div>
                )}
            </div>
        </div>
    );
};

export default OutputPanel;
