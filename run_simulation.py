import os
import sys
import subprocess
import time
import threading

def run_dashboard():
    print("Starting Dashboard...")
    subprocess.run(["streamlit", "run", "dashboard/app.py"])

def run_orchestrator():
    print("Starting Orchestrator...")
    # Add current dir to path
    sys.path.append(os.getcwd())
    from pipeline.orchestrator import Orchestrator
    orch = Orchestrator()
    orch.start_loop()

if __name__ == "__main__":
    print("=== AI-Augmented DevOps Framework Simulation ===")
    print("1. Starting Orchestrator (Background)...")
    
    # Run orchestrator in a separate thread
    orch_thread = threading.Thread(target=run_orchestrator)
    orch_thread.daemon = True
    orch_thread.start()
    
    time.sleep(2) # Wait for DB init
    
    print("2. Starting Dashboard...")
    print("The dashboard should open in your browser automatically.")
    run_dashboard()
