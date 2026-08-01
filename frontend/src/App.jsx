import React, { useState, useRef } from 'react';
import './App.css';

function App() {
  const [imageSrc, setImageSrc] = useState(null);
  const [imageFile, setImageFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const fileInputRef = useRef(null);

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      processFile(e.dataTransfer.files[0]);
    }
  };

  const handleFileSelect = (e) => {
    if (e.target.files && e.target.files[0]) {
      processFile(e.target.files[0]);
    }
  };

  const processFile = (file) => {
    if (!file.type.startsWith('image/')) {
      alert('Please upload an image file.');
      return;
    }
    setImageFile(file);
    setImageSrc(URL.createObjectURL(file));
    setResult(null);
  };

  const analyzeImage = async () => {
    if (!imageFile) return;

    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append('file', imageFile);

    try {
      // Assuming backend runs on localhost:8000
      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Failed to analyze image');
      }

      const data = await response.json();
      setResult(data.category);
    } catch (error) {
      console.error('Error:', error);
      setResult('error');
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setImageSrc(null);
    setImageFile(null);
    setResult(null);
  };

  return (
    <div className="app-container fade-in">
      <div className="glass-panel">
        <header className="header" style={{ paddingTop: '2rem' }}>
          <h1>Waste Segregation Bot</h1>
          <p>Upload an image to classify the waste type.</p>
        </header>

        <main style={{ padding: '0 2rem 2rem 2rem' }}>
          {!imageSrc ? (
            <div 
              className="upload-area"
              onDragOver={handleDragOver}
              onDrop={handleDrop}
              onClick={() => fileInputRef.current.click()}
            >
              <div className="upload-icon">📸</div>
              <div className="upload-text">Drag & drop an image here</div>
              <p style={{ color: 'var(--text-muted)' }}>or click to browse</p>
              <input 
                type="file" 
                className="hidden-input" 
                ref={fileInputRef} 
                accept="image/*" 
                onChange={handleFileSelect}
              />
            </div>
          ) : (
            <div className="preview-container">
              <img src={imageSrc} alt="Preview" className="image-preview" />
              
              {!loading && !result && (
                <div style={{ display: 'flex', gap: '1rem' }}>
                  <button className="btn-primary" onClick={analyzeImage}>
                    Analyze Image
                  </button>
                  <button className="btn-primary" style={{ background: 'transparent', border: '1px solid var(--border)' }} onClick={reset}>
                    Cancel
                  </button>
                </div>
              )}

              {loading && (
                <div style={{ textAlign: 'center' }}>
                  <div className="loader"></div>
                  <p>Analyzing...</p>
                </div>
              )}

              {result && result !== 'error' && (
                <div className="result-card fade-in">
                  <div className="result-title">Detected Category</div>
                  <div className="result-category">{result}</div>
                  <button className="btn-primary" style={{ marginTop: '1.5rem' }} onClick={reset}>
                    Classify Another
                  </button>
                </div>
              )}

              {result === 'error' && (
                <div className="result-card fade-in">
                  <div style={{ color: 'var(--error)', marginBottom: '1rem' }}>Error analyzing image.</div>
                  <button className="btn-primary" onClick={reset}>Try Again</button>
                </div>
              )}
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
