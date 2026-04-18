# Deepfake Detection Frontend

React + Vite frontend for deepfake detection system.

## Setup

Install dependencies:

```bash
npm install
```

## Running Locally

Start the development server:

```bash
npm run dev
```

The app will run at `http://localhost:5173`

## Building for Production

Create optimized production build:

```bash
npm run build
```

## Features

- **Drag & Drop Upload** - Easily upload images by dragging
- **Image Preview** - See the image before submitting
- **Real-time Predictions** - Get instant deepfake detection results
- **Confidence Scores** - Visual confidence percentage display
- **Error Handling** - Graceful error messages
- **Responsive Design** - Works on mobile, tablet, and desktop

## Configuration

Update the API URL in `src/App.jsx` if the backend runs on a different host:

```javascript
const API_URL = "http://localhost:5000/predict"; // Change this line
```

## Dependencies

- **React** - UI framework
- **Vite** - Fast build tool and dev server
- **Axios** - HTTP client for API calls
