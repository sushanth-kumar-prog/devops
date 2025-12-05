import time
import random
import torch
import numpy as np
import pandas as pd
from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.generators import DataGenerator
from data.storage import DataStorage
from green_ai.dqn_agent import DQNAgent
from security.scanner import SecurityScanner
from security.risk_engine import RiskEngine

class Orchestrator:
    def __init__(self):
        self.generator = DataGenerator()
        self.storage = DataStorage()
        self.scanner = SecurityScanner()
        self.risk_engine = RiskEngine()
        
        # Load DQN Agent
        self.agent = DQNAgent(state_size=3, action_size=2)
        try:
            self.agent.load('green_ai/models/dqn_scheduler.pth')
            print("Loaded DQN Agent.")
        except:
            print("Warning: DQN Agent model not found, using random weights.")

    def run_step(self):
        """Executes one step of the simulation loop."""
        print("--- Simulation Step ---")
        
        # 1. Generate & Store Data
        carbon_df = self.generator.generate_carbon_intensity(hours=1)
        telemetry_df = self.generator.generate_telemetry(num_records=1)
        
        # Use the single latest value
        current_ci = carbon_df.iloc[0]['carbon_intensity']
        self.storage.save_data('carbon_intensity', carbon_df)
        self.storage.save_data('telemetry', telemetry_df)
        
        # 2. Simulate a Developer Commit (Randomly)
        if random.random() < 0.3: # 30% chance of a commit
            print("New commit detected...")
            code_snippet = "def foo(): print('hello')"
            if random.random() < 0.1: # 10% chance of bad code
                code_snippet = "def run(): os.system('rm -rf /')"
            
            scan_result = self.scanner.scan_code(code_snippet)
            
            log_msg = f"Security Scan: {'Passed' if scan_result['is_secure'] else 'FAILED'}"
            self.storage.save_data('logs', pd.DataFrame([{
                'timestamp': datetime.now(),
                'level': 'INFO' if scan_result['is_secure'] else 'ERROR',
                'message': log_msg
            }]))
            
            # Risk Calculation
            risk = self.risk_engine.calculate_risk_score(scan_result, [], telemetry_df)
            print(f"Risk Score: {risk}")
            
        # 3. Green Scheduling Decision
        # State: [Carbon, Urgency, Size]
        state = [current_ci, random.random(), random.random()]
        action = self.agent.act(state)
        
        action_str = "RUN NOW" if action == 0 else "DELAY"
        print(f"Green Scheduler Decision: {action_str} (CI: {current_ci:.2f})")
        
        self.storage.save_data('logs', pd.DataFrame([{
            'timestamp': datetime.now(),
            'level': 'INFO',
            'message': f"Scheduler: {action_str} | CI: {current_ci:.0f}"
        }]))

    def start_loop(self, interval=2):
        print("Starting Orchestrator Loop...")
        while True:
            self.run_step()
            time.sleep(interval)

if __name__ == "__main__":
    from datetime import datetime
    import pandas as pd
    
    orch = Orchestrator()
    orch.start_loop()
