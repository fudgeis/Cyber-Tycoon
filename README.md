## cyber-tycoon
made this terminal game in python with rich where you run a server rack and try not to get wiped by waves of attacks.
keys

• d: defend (firewall blocks lv * 5, stealth cuts that in half)

• c: counter-hack (coin flip for 0 dmg and extra cash, otherwise you eat the full hit)

• a: abilities (emp shockwave, overclocked trace, kernel snapshot, all on cooldowns)

• r: repair (40 credits for +30 hp)

• s: shop (upgrade rack up to tier 3, firewall, or mining script)

• p: profile (best wave, total blocked, badges saved in save.json)

• q: quit

bosses show up every 5 waves with 2 phases, and leech enemies take 25 credits if you do not clear them. there is recruit, analyst, and elite at 
startup difficulties.

## running it

install Cyber-Tycoon.exe from https://github.com/fudgeis/Cyber-Tycoon/releases/tag/v1.0 and double click it on windows (audio uses winsound).

## or run from source:

```bash
git clone https://github.com/fudgeis/Cyber-Tycoon.git
cd Cyber-Tycoon
pip install -r requirements.txt
python main.py
```