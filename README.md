Quantitative Audit: Polkadot 2.0 Supply Shock & DAP Stress Test
Author: Hushikeash Srinivasulu | MSCSIS Student @ UNCW
Sector: Protocol Economics & DeAI

🎯 Executive Summary
This project simulates the March 14, 2026 Polkadot Supply Shock following the implementation of Referendum 1710. This audit uses adversarial modeling to stress-test whether the new Dynamic Allocation Pool (DAP) can prevent a liquidity death spiral under extreme market volatility.

📊 Key Findings
Simulation Result: Implementation of a 1.5x issuance burn during price volatility successfully maintains a supply floor below 1.705B DOT, effectively preventing a permanent liquidity trap.

🛠️ Methodology & Logic
Supply Shock: Modeled the transition from 120M annual issuance to a 56.88M capped rate starting March 14, 2026.

Adversarial Trigger: Modeled a "Fear Threshold" at 1.7B DOT circulating supply, triggering an initial 0.5% daily price decay.

Protocol Fix: implemented a Dynamic Burn Mechanism that triggers during price drops to stabilize the network by reducing circulating supply.

💻 Tech Stack
Language: Python 3.14

Libraries: Pandas, Matplotlib

Concepts: Agent-Based Modeling (ABM), Tokenomics, System Dynamics.