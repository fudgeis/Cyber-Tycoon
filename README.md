## Cyber-tycoon

<img width="1445" height="607" alt="Screenshot 2026-12-07 120525" src="https://github.com/user-attachments/assets/e69f48b4-470d-4174-81a1-561a33aec363" />

keys

made this terminal cyber defense and server tycoon game in python using rich. you run a data center rack, manage your hp and credits between waves, and try to survive as long as possible before incoming attacks wipe out your server.

## how the game works

every wave throws a random cyber threat at your server with a set amount of damage and a credit reward. instead of manually mining on separate turns, your passive mining income pays out automatically every time you clear a wave.
• difficulty modes at startup: pick between recruit (120 hp, 150 starting credits, 0.8x enemy damage), analyst (100 hp, 100 credits, 1.0x damage), or elite (80 hp, 75 credits, 1.3x damage with 1.25x credit rewards).
• wave scaling: every 5 waves, enemy damage and credit payouts scale up by 15% so late-game runs stay risky even after upgrading your defenses.
• random mid-run events: clearing a wave has a 30% chance to trigger a random event—getting a +75 credit drop, +25 hp liquid cooling heal, a free +1 firewall level, or taking -10 hp from a grid power spike.

## enemy types & bosses

• standard threats: phishing bots, ddos swarms, ransomware worms, and zero-day exploits with increasing base damage.
• stealth threats (rootkit ghost): cuts your firewall block in half when defending, so counter-hacking or using an ability is usually safer.
• leech threats (crypto-miner): drains 25 credits from your wallet if you fail a counter-hack or stop to repair while it is still active.
• two-phase bosses: every 5th wave spawns a boss (hydra botnet, quantum ransomware, or omega zero-day) with 2 shield phases—the first hit breaks its outer shield, and the second hit takes it down.

## controls & commands

• d (defend): blocks firewall level * 5 damage (halved against stealth enemies), takes any leftover damage, earns half the bounty plus your passive mining income, and advances the wave.
• c (counter-hack): 50% coin flip to block 100% of the damage and steal 1.5x credits (or 2x if overclocked trace is active). if it fails, you take full damage and stay on the same wave.
• a (abilities): opens your cooldown abilities menu:
	• emp shockwave (3-wave cooldown): skips the current threat with 0 damage taken and advances the wave.
	• overclocked trace (4-wave cooldown): makes your next counter-hack 100% guaranteed with a 2x credit payout.
	• kernel snapshot (5-wave cooldown): restores your server hp back to 100% for free.
• r (repair): spends 40 credits to restore +30 hp without advancing the wave.
• s (shop): upgrade your server rack (up to tier 3 quantum, which adds +50 max hp, +25/wave income, and fully heals you), upgrade your firewall (+5 block per level), or upgrade your mining script (+15 credits/wave).
• p (profile): opens your career stats and badge tracker saved locally in save.json (first blood, quantum architect, boss slayer, and elite operative).
• q (quit): shuts down the console.

## running it


windows executable (no python needed):

1. download Cyber-Tycoon.exe from the v1.0 release: https://github.com/fudgeis/Cyber-Tycoon/releases/tag/v1.0
2. double-click Cyber-Tycoon.exe to run it in windows terminal or command prompt (uses built-in winsound for audio cues).
## or run from source:

```bash
git clone https://github.com/fudgeis/Cyber-Tycoon.git
cd Cyber-Tycoon
pip install -r requirements.txt
python main.py
```


## Why i made it: 
I love using the rich library and its colorful themes and I wanted to rack up hours on Embassy (:)
