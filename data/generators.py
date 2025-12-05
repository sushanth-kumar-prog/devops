import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

class DataGenerator:
    def __init__(self):
        self.start_time = datetime.now()

    def generate_carbon_intensity(self, hours=24):
        """Generates synthetic carbon intensity data (gCO2/kWh)."""
        # Simulate a daily cycle: lower at night/mid-day (solar), higher at peak times
        timestamps = [self.start_time + timedelta(hours=i) for i in range(hours)]
        
        # Base pattern: Sine wave to simulate day/night cycle + random noise
        # Peak at 9 AM and 7 PM, Low at 2 AM and 1 PM
        ci_values = []
        for t in timestamps:
            hour = t.hour
            # Simple heuristic model for demo
            base = 200
            variation = 100 * np.sin((hour - 6) * np.pi / 12) # Cycle
            noise = np.random.normal(0, 20)
            ci = max(50, base + variation + noise) # Ensure positive
            ci_values.append(ci)
            
        return pd.DataFrame({'timestamp': timestamps, 'carbon_intensity': ci_values})

    def generate_telemetry(self, num_records=100):
        """Generates synthetic system metrics (CPU, Memory, Latency)."""
        data = []
        for _ in range(num_records):
            cpu = np.random.uniform(10, 90)
            memory = np.random.uniform(20, 80)
            latency = max(10, np.random.normal(50, 15) + (cpu * 0.5)) # Latency correlated with CPU
            
            # Introduce anomalies
            if random.random() < 0.05:
                cpu = 99.0
                latency += 200
                
            data.append({
                'timestamp': datetime.now(),
                'cpu_usage': cpu,
                'memory_usage': memory,
                'latency_ms': latency
            })
        return pd.DataFrame(data)

    def generate_logs(self, num_logs=50):
        """Generates synthetic CI/CD logs."""
        log_levels = ['INFO', 'WARNING', 'ERROR']
        messages = [
            "Build started",
            "Compiling source code...",
            "Running unit tests...",
            "Connection timeout to DB",
            "Deployment successful",
            "Security scan initiated",
            "Vulnerability found in package X",
            "Artifact uploaded"
        ]
        
        logs = []
        for _ in range(num_logs):
            level = random.choices(log_levels, weights=[0.7, 0.2, 0.1])[0]
            msg = random.choice(messages)
            if level == 'ERROR':
                msg = random.choice([m for m in messages if "timeout" in m or "Vulnerability" in m])
            
            logs.append({
                'timestamp': datetime.now(),
                'level': level,
                'message': msg
            })
        return pd.DataFrame(logs)

if __name__ == "__main__":
    gen = DataGenerator()
    print("Carbon Data Head:")
    print(gen.generate_carbon_intensity(5).head())
    print("\nTelemetry Data Head:")
    print(gen.generate_telemetry(5).head())
