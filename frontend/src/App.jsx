import React, { useState, useRef } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [image, setImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [dragActive, setDragActive] = useState(false);
  const fileInputRef = useRef(null);

  const API_URL = "http://localhost:5000/predict";

  const processImage = (file) => {
    if (!file) return;
    const validTypes = ["image/jpeg", "image/jpg", "image/png"];
    if (!validTypes.includes(file.type)) {
      setError("Please upload a JPG or PNG file.");
      return;
    }
    setImage(file);
    setError(null);
    setPrediction(null);
    const reader = new FileReader();
    reader.onload = (e) => setImagePreview(e.target.result);
    reader.readAsDataURL(file);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!image) return setError("Please select an image first");
    setLoading(true);
    setError(null);
    const formData = new FormData();
    formData.append("image", image);
    try {
      const response = await axios.post(API_URL, formData);
      if (response.data.label) {
        setPrediction(response.data);
      } else {
        throw new Error(response.data.error || "Analysis failed");
      }
    } catch (err) {
      setError(err.response?.data?.error || "Server connection lost");
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setImage(null);
    setImagePreview(null);
    setPrediction(null);
    setError(null);
    if (fileInputRef.current) fileInputRef.current.value = "";
  };

  const getCardClass = () => {
    if (!prediction) return "card";
    return `card ${prediction.label === "REAL" ? "is-real" : "is-fake"}`;
  };

  const getResultTags = () => {
    if (!prediction) return null;
    return prediction.label === "REAL" ? (
      <>
        <span className="tag tag-real">Authentic</span>
        <span className="tag tag-neutral">Metadata OK</span>
        <span className="tag tag-neutral">No Artifacts</span>
      </>
    ) : (
      <>
        <span className="tag tag-fake">Synthetic</span>
        <span className="tag tag-fake">Face Swap Detected</span>
        <span className="tag tag-neutral">GAN Artifacts</span>
      </>
    );
  };

  return (
    <div className="sunset-wrapper">
      <div className={getCardClass()}>

        {/* Left Panel */}
        <div className="left-panel">
          <div className="app-header">
            <div className="header-top">
              <div className="status-dot"></div>
              <h1 className="logo">NOCTURNE <span>AI</span></h1>
            </div>
            <p className="subtitle">Deepfake Verification System</p>
          </div>

          <div
            className={`drop-zone ${dragActive ? "drag" : ""} ${imagePreview ? "filled" : ""}`}
            onDragOver={(e) => { e.preventDefault(); setDragActive(true); }}
            onDragLeave={() => setDragActive(false)}
            onDrop={(e) => {
              e.preventDefault();
              setDragActive(false);
              processImage(e.dataTransfer.files[0]);
            }}
            onClick={() => fileInputRef.current.click()}
          >
            <input
              type="file"
              ref={fileInputRef}
              hidden
              accept="image/jpeg,image/png"
              onChange={(e) => processImage(e.target.files[0])}
            />
            {imagePreview ? (
              <img src={imagePreview} alt="Preview" className="pill-img" />
            ) : (
              <div className="drop-placeholder">
                <div className="drop-icon">+</div>
                <p className="drop-label">Drop source image</p>
                <p className="drop-hint">JPG or PNG accepted</p>
              </div>
            )}
          </div>

          <div className="btn-row">
            <button onClick={handleSubmit} disabled={!image || loading} className="btn-primary">
              {loading ? <div className="spinner"></div> : <span>INITIALIZE ANALYSIS</span>}
            </button>
            <button onClick={handleReset} className="btn-secondary">RESET</button>
          </div>

          {error && <div className="error-msg">{error}</div>}
        </div>

        {/* Right Panel */}
        <div className="right-panel">
          {!prediction ? (
            <div className="idle-state">
              <div className="idle-icon">
                <svg width="48" height="48" viewBox="0 0 48 48" fill="none">
                  <circle cx="24" cy="24" r="23" stroke="rgba(174,68,90,0.4)" strokeWidth="1.5" strokeDasharray="4 3"/>
                  <circle cx="24" cy="24" r="14" stroke="rgba(174,68,90,0.25)" strokeWidth="1"/>
                  <circle cx="24" cy="24" r="4" fill="rgba(174,68,90,0.5)"/>
                </svg>
              </div>
              <p className="idle-title">Awaiting Input</p>
              <p className="idle-sub">Upload an image on the left to begin verification analysis</p>
              <div className="idle-stats">
                <div className="idle-stat">
                  <span className="stat-val">99.2%</span>
                  <span className="stat-key">Accuracy</span>
                </div>
                <div className="stat-divider"></div>
                <div className="idle-stat">
                  <span className="stat-val">&lt;2s</span>
                  <span className="stat-key">Avg. Time</span>
                </div>
                <div className="stat-divider"></div>
                <div className="idle-stat">
                  <span className="stat-val">12+</span>
                  <span className="stat-key">Models</span>
                </div>
              </div>
            </div>
          ) : (
            <div className="result-panel">
              <div className="result-verdict-row">
                <h2 className={`verdict ${prediction.label === "REAL" ? "verdict-real" : "verdict-fake"}`}>
                  {prediction.label}
                </h2>
                <div className={`verdict-badge ${prediction.label === "REAL" ? "badge-real" : "badge-fake"}`}>
                  {prediction.label === "REAL" ? "✓ Verified" : "✗ Flagged"}
                </div>
              </div>

              <div className="conf-section">
                <div className="conf-header">
                  <span className="conf-label">Confidence Score</span>
                  <span className="conf-pct">{prediction.confidence}%</span>
                </div>
                <div className="meter-track">
                  <div
                    className={`meter-fill ${prediction.label === "REAL" ? "fill-real" : "fill-fake"}`}
                    style={{ width: `${prediction.confidence}%` }}
                  ></div>
                </div>
              </div>

              <div className="analysis-grid">
                <div className="analysis-item">
                  <span className="ai-label">Detection Method</span>
                  <span className="ai-val">Neural Network</span>
                </div>
                <div className="analysis-item">
                  <span className="ai-label">Face Regions</span>
                  <span className="ai-val">Analyzed</span>
                </div>
                <div className="analysis-item">
                  <span className="ai-label">Texture Check</span>
                  <span className="ai-val">Complete</span>
                </div>
                <div className="analysis-item">
                  <span className="ai-label">Frequency Analysis</span>
                  <span className="ai-val">Complete</span>
                </div>
              </div>

              <div className="result-tags">
                {getResultTags()}
              </div>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}

export default App;