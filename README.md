# netguard: cyber tycoon

a terminal-based cyber defense and server tycoon game i built in python using the `rich` library. you manage a data center rack, block incoming cyber attacks, counter-hack threats for extra cash, and try to survive as many waves as possible before your server hp hits 0.

<img width="1445" height="607" alt="Screenshot 2026-12-07 120525" src="https://github.com/user-attachments/assets/bfa59738-8e60-4d56-92d2-fd3edd54529a" />


## what's in the game
- **3 difficulty modes:** recruit (easy), analyst (normal), and elite (hardcore) with different starting hp, credits, and enemy damage scaling.
- **evolving ascii server rack:** upgrade your hardware from a basic tier 1 rack all the way to a tier 3 quantum server, plus level up your firewall and passive mining script.
- **active cyber abilities (`[a]`):** use cooldown abilities like *emp shockwave* (skips a wave safely), *overclocked trace* (guarantees a 2x counter-hack), and *kernel snapshot* (full heal).
- **special enemies & 2-phase bosses:** watch out for *stealth* threats that pierce half your firewall, *leech* trojans that steal credits if you miss, and 2-phase bosses every 5 waves.
- **career stats & badges (`[p]`):** tracks your all-time best wave, total threats blocked, and unlockable badges (`first blood`, `quantum architect`, `boss slayer`, and `elite operative`).

## controls
- **`[d]` defend:** uses your firewall (`lv x 5`) to block incoming damage and earns safe credits + passive income.
- **`[c]` counter-hack:** 50/50 gamble — either block all damage and steal `1.5x` credits (or `2x` with overclock), or fail and take full damage.
- **`[a]` abilities:** open your active cyber abilities menu.
- **`[r]` repair (`$40`):** patch up `+30` server hp.
- **`[s]` shop:** upgrade your server rack, firewall, or mining script.
- **`[p]` profile:** check your all-time records and unlocked badges.
- **`[q]` quit:** close the game.

## how to play

### windows exe (easiest way, no python needed)
1. head over to the [releases](https://github.com) page and download `NetGuardTycoon.exe`.
2. double-click it to run directly in your terminal.

### run from source
```bash
git clone https://github.com
cd Cyber-Tycoon
pip install -r requirements.txt
python main.py
```
