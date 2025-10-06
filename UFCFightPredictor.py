# Author: Parth Patel
# Project: UFC Fight Predictor
# Description: Simple UFC analytics program that compares two fighters using basic statistics and a lightweight prediction model.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Data Collection / API Integration ---

def get_fighter_stats(fighter_name):
    """
    Normally, this would use a UFC API or scraper.
    For this demo, it returns placeholder stats for two fighters.
    """
    
    if fighter_name == "Fighter A":
        # Striker type: high SLpM, decent defense
        return {
            'Name': 'Fighter A',
            'Wins': 18,
            'Losses': 4,
            'Draws': 0,
            'SLpM': 5.50,  # Significant Strikes Landed per Minute
            'Str_Def': 60  # Strike Defense %
        }
    elif fighter_name == "Fighter B":
        # Grappler type: lower SLpM, stronger defense
        return {
            'Name': 'Fighter B',
            'Wins': 14,
            'Losses': 2,
            'Draws': 0,
            'SLpM': 3.10,
            'Str_Def': 68
        }
    else:
        # Default case if name not found
        return {'Name': fighter_name, 'Wins': 0, 'Losses': 0, 'Draws': 0, 'SLpM': 0.0, 'Str_Def': 0}


# Define the matchup
fighter1_name = "Fighter A"
fighter2_name = "Fighter B"

fighter1_data = get_fighter_stats(fighter1_name)
fighter2_data = get_fighter_stats(fighter2_name)

# Create DataFrame for easy manipulation
df = pd.DataFrame([fighter1_data, fighter2_data])

# --- 2. Simple Analytics / Model ---

# Win Rate (%)
df['Total_Fights'] = df['Wins'] + df['Losses'] + df['Draws']
df['Win_Rate'] = np.where(df['Total_Fights'] > 0,
                          (df['Wins'] / df['Total_Fights']) * 100,
                          0)

# Striking Differential (Effective Strikes considering opponent defense)
f1_slpm = df.loc[0, 'SLpM']
f2_slpm = df.loc[1, 'SLpM']
f1_def = df.loc[0, 'Str_Def'] / 100
f2_def = df.loc[1, 'Str_Def'] / 100

f1_effective_strikes = f1_slpm * (1 - f2_def)
f2_effective_strikes = f2_slpm * (1 - f1_def)

# Weighted Prediction Score (Win Rate: 60%, Striking: 40%)
f1_win_rate = df.loc[0, 'Win_Rate']
f2_win_rate = df.loc[1, 'Win_Rate']

total_effective_strikes = f1_effective_strikes + f2_effective_strikes
f1_strike_ratio = f1_effective_strikes / total_effective_strikes
f2_strike_ratio = f2_effective_strikes / total_effective_strikes

weight_win_rate = 0.6
weight_striking = 0.4

f1_prediction_score = (f1_win_rate * weight_win_rate) + (f1_strike_ratio * 100 * weight_striking)
f2_prediction_score = (f2_win_rate * weight_win_rate) + (f2_strike_ratio * 100 * weight_striking)

total_score = f1_prediction_score + f2_prediction_score
f1_likelihood = round((f1_prediction_score / total_score) * 100, 2)
f2_likelihood = round((f2_prediction_score / total_score) * 100, 2)

predicted_winner = fighter1_name if f1_likelihood > f2_likelihood else fighter2_name

# --- 3. Data Visualization ---

names = [fighter1_name, fighter2_name]
likelihoods = [f1_likelihood, f2_likelihood]
colors = ['#FF4500', '#1E90FF']  # Red & Blue corner colors

plt.figure(figsize=(8, 6))
bars = plt.bar(names, likelihoods, color=colors)

# Add % labels above bars
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval}%', 
             ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.ylim(0, 100)
plt.title('UFC Fight Prediction Likelihood', fontsize=14, fontweight='bold')
plt.ylabel('Prediction Likelihood (%)', fontsize=12)
plt.xlabel('Fighter', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- 4. Summary Report ---

print("\n================ UFC FIGHT PREDICTION REPORT ================\n")
print(df[['Name', 'Wins', 'Losses', 'Draws', 'Win_Rate', 'SLpM', 'Str_Def']].to_string(index=False))
print("\n-------------------------------------------------------------")
print(f"Effective Strikes: {fighter1_name} = {f1_effective_strikes:.2f}, {fighter2_name} = {f2_effective_strikes:.2f}")
print(f"Prediction Likelihood: {fighter1_name} = {f1_likelihood}%, {fighter2_name} = {f2_likelihood}%")
print("-------------------------------------------------------------")
print(f"✅ Predicted Winner: {predicted_winner}")
print("=============================================================\n")
print("Code Execution Complete. Check the generated chart and report above.")
