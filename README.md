# Waste Segregation Bot

A software-based Waste Segregation prototype integrating a Deep Learning Model (PyTorch), a high-performance Backend API (FastAPI), and a modern, beautiful Frontend Interface (React/Vite).

## Project Architecture

This project is organized into multiple components to ensure a clear separation of concerns:

- **model/**: Contains the PyTorch neural network scaffolding (using ResNet18) and the inference pipeline for classifying waste into categories (e.g., plastic, metal, glass, paper, cardboard).
- **backend/**: Contains the FastAPI application. It acts as the bridge, exposing a `/predict` endpoint that takes image uploads, routes them to the ML model, and returns the classification.
- **frontend/**: A React application built with Vite. It features a modern design (glassmorphism, CSS animations, drag-and-drop interface) for an interactive user experience.

## Getting Started

You can run this project either natively or using Docker.

### Option A: Using Docker (Recommended)

1. Make sure you have Docker and Docker Compose installed.
2. Open a terminal in the project root and run:
   ```bash
   docker-compose up --build
   ```
3. The Web UI will be available at `http://localhost:5173`.
4. The Backend API will be available at `http://localhost:8000`.

### Option B: Native Setup

#### 1. Backend Setup
Open a terminal and navigate to the project root:
```bash
# Create and activate virtual environment
python -m venv venv
# Windows: venv\Scripts\activate | Mac/Linux: source venv/bin/activate

# Install dependencies and start server
pip install -r requirements.txt
python backend/main.py
```

#### 2. Frontend Setup
Open a new terminal and navigate to the `frontend` directory:
```bash
cd frontend
npm install
npm run dev
```
The Web UI will be available at `http://localhost:5173`.

## How to Use
1. Open the frontend in your browser.
2. Drag and drop an image of waste into the upload area (or click to select a file).
3. Click "Analyze Image".
4. The system will pass the image to the model and display the predicted waste category.

## Phased Development Strategy
- `phase-1-setup`: Initial structure and dependencies.
- `phase-2-ml-model`: PyTorch definitions and inference wrapper.
- `phase-3-backend-api`: FastAPI backend integration.
- `phase-4-frontend`: React UI implementation.
- `phase-5-final-integration`: Final integration and documentation.
- `phase-6-dockerization`: Containerized the application with Docker and Docker Compose.
- `phase-7-model-training`: Consolidated datasets and built the model training pipeline.