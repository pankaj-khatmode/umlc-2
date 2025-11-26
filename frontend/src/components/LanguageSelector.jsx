import React from 'react';

const languages = [
  { id: 'python', name: 'Python (3.x)' },
  { id: 'java', name: 'Java (OpenJDK)' },
  { id: 'javascript', name: 'JavaScript (Node.js)' },
  { id: 'c', name: 'C (GCC)' },
  { id: 'cpp', name: 'C++ (G++)' },
];

const LanguageSelector = ({ language, setLanguage }) => {
  return (
    <div className="language-selector">
      <label htmlFor="language-select">Language:</label>
      <select
        id="language-select"
        value={language}
        onChange={(e) => setLanguage(e.target.value)}
      >
        {languages.map((lang) => (
          <option key={lang.id} value={lang.id}>
            {lang.name}
          </option>
        ))}
      </select>
    </div>
  );
};

export default LanguageSelector;
