class RiskEngine:
    def __init__(self):
        pass

    def calculate_risk_score(self, security_scan_result, iac_issues, telemetry_data):
        """Calculates a risk score (0-100) based on various factors."""
        score = 0
        
        # 1. Security Scan Impact
        if not security_scan_result['is_secure']:
            score += 50 # High penalty for security flaws
            
        # 2. IaC Issues Impact
        score += len(iac_issues) * 10
        
        # 3. Operational Stability (from Telemetry)
        # If recent latency is high, risk is higher
        if not telemetry_data.empty:
            avg_latency = telemetry_data['latency_ms'].mean()
            if avg_latency > 100:
                score += 20
            elif avg_latency > 50:
                score += 10
                
        return min(100, score)

if __name__ == "__main__":
    import pandas as pd
    engine = RiskEngine()
    telemetry = pd.DataFrame({'latency_ms': [60, 55, 120]})
    print("Risk Score:", engine.calculate_risk_score({'is_secure': False}, ['Privileged container'], telemetry))
