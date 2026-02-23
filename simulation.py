import pandas as pd
import matplotlib.pyplot as plt

# 1. INITIAL STATE (Feb 22, 2026 Data)
initial_state = {
    'circulating_supply': 1667000000, # Current DOT supply
    'price_usd': 4.20,                # Current market price
    'day': 0
}

# 2. THE LAWS OF PHYSICS (Supply Shock + Fear + Dynamic Burn Fix)
def run_day(current_state):
    # --- Part A: March 14, 2026 Supply Shock ---
    if current_state['day'] < 20:
        daily_mint = 328767  # Old inflation rate
    else:
        daily_mint = 155835  # New Polkadot 2.0 capped rate
    
    # --- Part B: Adversarial Fear & Dynamic Fix ---
    # If supply crosses the 1.7B 'Fear Threshold'
    if current_state['circulating_supply'] > 1700000000:
        # Price starts dropping due to market sentiment
        current_state['price_usd'] *= 0.995 
        
        # THE FIX: Trigger Dynamic Burn
        # We redirect issuance into the Dynamic Allocation Pool (DAP) or burn it
        burn_amount = daily_mint * 1.5 
        daily_mint -= burn_amount 
    
    # Update state
    current_state['circulating_supply'] += daily_mint
    current_state['day'] += 1
    return current_state

# 3. RUN THE TIME MACHINE
history = []
current_world = initial_state.copy()

for _ in range(365):
    current_world = run_day(current_world.copy())
    history.append({
        'day': current_world['day'],
        'supply': current_world['circulating_supply'],
        'price': current_world['price_usd']
    })

df = pd.DataFrame(history)

# 4. VISUALIZE THE "FIXED" ECONOMY
fig, ax1 = plt.subplots(figsize=(12, 6))

# Left Axis: Supply
ax1.set_xlabel('Days from Feb 22, 2026')
ax1.set_ylabel('Circulating Supply (DOT)', color='hotpink')
ax1.plot(df['day'], df['supply'], color='hotpink', linewidth=2, label='DOT Supply')
ax1.tick_params(axis='y', labelcolor='hotpink')

# Right Axis: Price
ax2 = ax1.twinx()
ax2.set_ylabel('Price (USD)', color='royalblue')
ax2.plot(df['day'], df['price'], color='royalblue', linewidth=2, linestyle='--', label='Price (Stabilized)')
ax2.tick_params(axis='y', labelcolor='royalblue')

# Annotations for Recruiters
plt.title("Polkadot 2.0: Supply Shock & Dynamic Burn Stabilization (2026)")
ax1.axvline(x=20, color='red', linestyle=':', label='March 14 Shock')
ax1.grid(alpha=0.3)
fig.tight_layout()

print("Simulation complete. Showing the stabilized 'God Mode' graph...")
plt.show()