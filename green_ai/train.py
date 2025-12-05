import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import os
import sys

# Add parent directory to path to import data modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.generators import DataGenerator
from green_ai.lstm_model import CarbonLSTM, create_sequences
from green_ai.dqn_agent import DQNAgent

def train_lstm():
    print("Training LSTM Model...")
    gen = DataGenerator()
    # Generate 30 days of data for training
    df = gen.generate_carbon_intensity(hours=24*30)
    data = df['carbon_intensity'].values.astype(float)
    
    # Normalize
    mean = data.mean()
    std = data.std()
    data_norm = (data - mean) / std
    
    seq_length = 24
    X, y = create_sequences(data_norm, seq_length)
    
    X = torch.from_numpy(X).float().unsqueeze(-1) # (batch, seq, feature)
    y = torch.from_numpy(y).float().unsqueeze(-1)
    
    model = CarbonLSTM()
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    
    epochs = 50
    for epoch in range(epochs):
        outputs = model(X)
        optimizer.zero_grad()
        loss = criterion(outputs, y)
        loss.backward()
        optimizer.step()
        
        if (epoch+1) % 10 == 0:
            print(f'Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}')
            
    torch.save(model.state_dict(), 'green_ai/models/lstm_carbon.pth')
    print("LSTM Model saved.")

def train_dqn():
    print("\nTraining DQN Agent...")
    # Environment simulation:
    # State: [Current Carbon Intensity, Task Urgency (0-1), Task Size (0-1)]
    # Action: 0 (Run Now), 1 (Delay 1 hour), 2 (Delay 2 hours) ... let's keep it simple: 0=Run, 1=Delay
    
    state_size = 3
    action_size = 2
    agent = DQNAgent(state_size, action_size)
    
    episodes = 100
    batch_size = 32
    
    for e in range(episodes):
        # Reset state
        carbon_intensity = np.random.uniform(50, 400)
        urgency = np.random.random()
        task_size = np.random.random()
        state = np.array([carbon_intensity, urgency, task_size])
        
        total_reward = 0
        done = False
        steps = 0
        
        while not done and steps < 10: # Max 10 steps per episode
            action = agent.act(state)
            
            # Reward Logic
            # If Run (0): Reward = -Carbon * Size + Urgency * 100
            # If Delay (1): Reward = -Urgency * 10 (penalty for delay) + Potential lower carbon next step
            
            reward = 0
            next_carbon = max(50, carbon_intensity + np.random.normal(0, 20)) # Random walk
            next_urgency = min(1.0, urgency + 0.1) # Urgency increases
            
            if action == 0: # Run
                cost = (carbon_intensity / 400) * task_size * 50 # Normalized cost
                value = urgency * 50
                reward = value - cost
                done = True # Task completed
            else: # Delay
                reward = -5 # Penalty for waiting
                carbon_intensity = next_carbon
                urgency = next_urgency
                steps += 1
            
            next_state = np.array([next_carbon, next_urgency, task_size])
            agent.remember(state, action, reward, next_state, done)
            state = next_state
            total_reward += reward
            
            if done:
                break
                
        if len(agent.memory) > batch_size:
            agent.replay(batch_size)
            
        if (e+1) % 20 == 0:
            print(f"Episode: {e+1}/{episodes}, Score: {total_reward:.2f}, Epsilon: {agent.epsilon:.2f}")
            
    agent.save('green_ai/models/dqn_scheduler.pth')
    print("DQN Agent saved.")

if __name__ == "__main__":
    os.makedirs('green_ai/models', exist_ok=True)
    train_lstm()
    train_dqn()
