# Waste Segregation Bot

A software-based Waste Segregation prototype integrating a Deep Learning Model (PyTorch), a high-performance Backend API (FastAPI), and a modern, beautiful Frontend Interface (React/Vite).

## Project Architecture

This project is organized into multiple components to ensure a clear separation of concerns:

- **model/**: Contains the PyTorch neural network scaffolding (using ResNet18) and the inference pipeline for classifying waste into categories (e.g., plastic, metal, glass, paper, cardboard).
- **backend/**: Contains the FastAPI application. It acts as the bridge, exposing a `/predict` endpoint that takes image uploads, routes them to the ML model, and returns the classification.
- **frontend/**: A React application built with Vite. It features a modern design (glassmorphism, CSS animations, drag-and-drop interface) for an interactive user experience.

## Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+

### 1. Backend Setup

Open a terminal and navigate to the project root:

```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
# Activate on Windows:
venv\Scripts\activate
# Activate on Mac/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Start the FastAPI server
python backend/main.py
```
The API will be available at `http://localhost:8000`.

### 2. Frontend Setup

Open a new terminal and navigate to the `frontend` directory:

```bash
cd frontend

# Install Node.js dependencies
npm install

# Start the development server
npm run dev
```
The Web UI will be available at `http://localhost:5173`.

## How to Use
1. Open the frontend in your browser.
2. Drag and drop an image of waste into the upload area (or click to select a file).
3. Click "Analyze Image".
4. The system will pass the image to the model and display the predicted waste category.

## Phased Development Strategy
This project was developed in iterative phases, with each phase tracked on a dedicated branch:
- `phase-1-setup`: Initial structure and dependencies.
- `phase-2-ml-model`: PyTorch definitions and inference wrapper.
- `phase-3-backend-api`: FastAPI backend integration.
- `phase-4-frontend`: React UI implementation.
- `phase-5-final-integration`: Final integration and documentation.