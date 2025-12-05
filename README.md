# AI-Augmented DevOps Framework - User Guide

## Overview
This project simulates an AI-Augmented DevOps pipeline with three core features:
1.  **Green AI**: Optimizes task scheduling based on Carbon Intensity using LSTM and DQN models.
2.  **Security-Aware DevOps**: Scans code for vulnerabilities using a CNN model and checks IaC configurations.
3.  **XAI Dashboard**: Visualizes real-time metrics, risks, and provides human oversight.

## Prerequisites
- Python 3.8+
- Installed dependencies: `pip install -r requirements.txt`

## How to Run
1.  **Train the Models** (First time only):
    ```bash
    python green_ai/train.py
    ```
    This will generate `lstm_carbon.pth` and `dqn_scheduler.pth` in `green_ai/models/`.

2.  **Run the Simulation**:
    ```bash
    python run_simulation.py
    ```
    This script will:
    - Start the **Orchestrator** in the background (generating data and making AI decisions).
    - Launch the **Streamlit Dashboard** in your default web browser.

## What to Observe
- **Dashboard**: Watch the "Carbon Intensity" graph update in real-time.
- **Logs**: See "Green Scheduler" decisions (RUN NOW vs DELAY) change based on carbon intensity.
- **Security**: Occasional "Security Scan: FAILED" alerts will appear, increasing the Risk Score.
- **Override**: Click the "Override AI Decision" button to simulate human intervention.
