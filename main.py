import json
import os
import random
import time 
try:
     import winsound
except ImportError:
     winsound = None
from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.prompt import Prompt
from rich import box 

console = Console()
SAVE_FILE = "save.json"

THREATS = [
     {"name": "Phishing Bot","damage":15,"reward": 30, "trait":"NORMAL"},
     {"name": "DDoS Swarm", "damage": 25, "reward": 50, "trait":"NORMAL"},
     {"name": "Rootkit Ghost [STEALTH]", "damage":32, "reward": 80, "trait":"STEALTH"},
     {"name": "Crypto-Miner [LEECH]", "damage": 22, "reward": 70, "trait": "LEECH"},
     {"name": "RansomWare Worm", "damage": 35, "reward": 75, "trait": "NORMAL"},
     {"name": "Zero-Day Exploit", "damage":50, "reward":110,"trait": "NORMAL"},
]

BOSS_THREATS = [
     {"name": "[BOSS] Hydra Botnet", "damage": 65, "reward": 225, "trait": "BOSS", "phases": 2},
     {"name": "[BOSS] Quantum Ransomeware", "damage": 80, "reward": 300, "trait": "BOSS", "phases":2},
     {"name": "[BOSS]Omega Zaero-Day", "damage":95, "reward": 350, "trait": "BOSS", "phases": 2},
]

def load_records() -> dict:
     if os.path.exists(SAVE_FILE):
         with open(SAVE_FILE, "r") as f:
             data = json.load(f)
             if "badges" not in data:
                 data["badges"] = []
             return data 
     return {"best_wave": 1, "career_blocked": 0, "badges": []}

def save_records(records: dict):
     with open (SAVE_FILE, "w") as f:
          json.dump(records, f, indent=4)

def update_badges(state: dict, records: dict) -> list:
     unlocked = set(records.get("badges", []))
     if state["blocked"] >= 1:
          unlocked.add("FIRST BLOOD")
     if state["rack_level"] >= 3:
          unlocked.add("QUANTUM ARCHITECT")
     if state["wave"] > 5:
          unlocked.add("BOSS SLAYER")
     if state["mode"] == "ELITE" and state["wave"] >= 10:
          unlocked.add("ELITE OPERATIVE")
     records["badges"] = sorted(list(unlocked))
     return records["badges"]

def trigger_random_event(state: dict) -> str:
     if random.random() > 0.30:
          return ""
     event = random.choice(["grant", "cooling", "surge", "intel"])
     if event == "grant":
          state["credits"] += 75
          return " [bold green][EVENT]Hack CLub Grant Drop: +$75 credits![/bold green]"
     elif event == "cooling":
          state["hp"] = min(state["max_hp"], state["hp"] + 25)
          return " [bold cyan][EVENT] Liquid Cooling Surge: +25 HP restored![/bold cyan]"
     elif event == "surge":
          state["hp"] = max(1, state["hp"] - 10)
          return " [bold red][EVENT] Grid Power Spike: -10 HP restored![/bold red]"
     else:
          state["firewall"] += 1
          return f" [bold yellow][EVENT] Zero-Day Intel Leak: Firewall upgraded to Lv.{state['firewall']}![/bold yellow]"

def play_sfx(kind: str):
     if not winsound:
          return
     try:
          if kind == "defend":
               winsound.MessageBeep(winsound.MB_OK)
          elif kind == "counter_win":
               winsound.MessageBeep(winsound.MB_ICONASTERISK)
          elif kind == "damage":
               winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
          elif kind == "upgrade":
               winsound.MessageBeep(winsound.MB_ICONASTERISK)
          elif kind == "gameover":
               winsound.MessageBeep(winsound.MB_ICONHAND)
     except Exception:
          pass

def select_difficulty() -> dict:
     console.clear()
     lines = [
        "[bold cyan]====================================================[/bold cyan]",
        "[bold cyan]   NETGUARD OS v2.0 — SELECT SECURITY CLEARANCE     [/bold cyan]",
        "[bold cyan]====================================================[/bold cyan]",
        "[bold green][1] Recruit (Easy)[/bold green]   — $150 Credits | 120 HP | 0.8x Enemy DMG",
        "[bold yellow][2] Analyst (Normal)[/bold yellow] — $100 Credits | 100 HP | 1.0x Enemy DMG",
        "[bold red][3] Elite (Hardcore)[/bold red] — $75 Credits  | 80 HP  | 1.3x Enemy DMG (+25% $)",
        "[bold cyan]====================================================[/bold cyan]",
     ]
     for line in lines:
          console.print(line)
          time.sleep(0.08)
          
     choice = Prompt.ask("Select mode", choices=["1","2","3"], show_choices=False)
     if choice == "1":
          return {"label": "RECRUIT", "credits": 150, "hp": 120, "dmg_mult": 0.8, "reward_mult": 1.0}
     elif choice == "3":
          return {"label": "ELITE", "credits": 75, "hp": 80, "dmg_mult": 1.3, "reward_mult": 1.25}
     return {"label": "ANALYST", "credits": 100, "hp": 100, "dmg_mult": 1.0, "reward_mult": 1.0}

def get_next_threat(wave: int) -> dict:
    base = random.choice(BOSS_THREATS) if wave % 5 == 0 else random.choice(THREATS)
    scale = 1.0 + ((wave - 1) // 5) * 0.15
    return {
        "name": base["name"],
        "damage": int(base["damage"] * scale),
        "reward": int(base["reward"] * scale),
        "trait": base.get("trait", "NORMAL"),
        "phases": base.get("phases", 1),
    }
     
def get_server_art(rack_level: int, hp: int) -> str:
    status_light = "[bold green]●ONLINE[/bold green]" if hp > 40 else "[bold red]●CRITICAL[/bold red]"
    if rack_level == 1:
         return (
            f"   [dim]┌──────────────────────┐[/dim]\n"
            f"   [dim]│[/dim]  [cyan]RACK TIER 1 (BASIC)[/cyan] [dim]│[/dim]\n"
            f"   [dim]│[/dim]  {status_light}           [dim]│[/dim]\n"
            f"   [dim]│[/dim]  [white][====........] CPU[/white]  [dim]│[/dim]\n"
            f"   [dim]│[/dim]  [white][==..........] RAM[/white]  [dim]│[/dim]\n"
            f"   [dim]└──────────────────────┘[/dim]"
        )
    elif rack_level == 2:
         return (
              f"   [cyan]╔══════════════════════╗[/cyan]\n"
              f"   [cyan]║[/cyan] [bold cyan]RACK TIER 2 (PRO)[/bold cyan]    [cyan]║[/cyan]\n"
              f"   [cyan]║[/cyan] {status_light}             [cyan]║[/cyan]\n"
              f"   [cyan]║[/cyan] [green][========....] CPU[/green]   [cyan]║[/cyan]\n"
              f"   [cyan]║[/cyan] [green][======......] RAM[/green]   [cyan]║[/cyan]\n"
              f"   [cyan]║[/cyan] [yellow][firewall active][/yellow]     [cyan]║[/cyan]\n"
              f"   [cyan]╚══════════════════════╝[/cyan]"
         )
    else:
         return (
            f"   [magenta]╔══════════════════════╗[/magenta]\n"
            f"   [magenta]║[/magenta] [bold magenta]RACK TIER 3 (QUANTUM)[/bold magenta][magenta]║[/magenta]\n"
            f"   [magenta]║[/magenta] {status_light}            [magenta]║[/magenta]\n"
            f"   [magenta]║[/magenta] [bold green][============] CPU[/bold green]  [magenta]║[/magenta]\n"
            f"   [magenta]║[/magenta] [bold green][============] RAM[/bold green]  [magenta]║[/magenta]\n"
            f"   [magenta]║[/magenta] [bold cyan][AI DEFENSE GRID][/bold cyan]    [magenta]║[/magenta]\n"
            f"   [magenta]╚══════════════════════╝[/magenta]"
        )

def tick_cooldowns(state: dict):
     for key in state["cooldowns"]:
          if state["cooldowns"][key] > 0:
               state["cooldowns"][key] -= 1

def open_abilities_menu(state: dict):
    cd = state["cooldowns"]
    emp_status = "[bold green]READY[/bold green]" if cd["emp"] == 0 else f"[bold red]{cd['emp']} waves[/bold red]"
    trace_status = "[bold green]READY[/bold green]" if cd["trace"] == 0 else f"[bold red]{cd['trace']} waves[/bold red]"
    snap_status = "[bold green]READY[/bold green]" if cd["snap"] == 0 else f"[bold red]{cd['snap']} waves[/bold red]"

    console.print(Panel(
        f"[bold cyan]ACTIVE CYBER ABILITIES[/bold cyan]\n\n"
        f"[bold cyan][1] EMP Shockwave[/bold cyan] ({emp_status}) — Bypass current threat (0 DMG) & advance wave.\n"
        f"[bold magenta][2] Overclocked Trace[/bold magenta] ({trace_status}) — Next Counter-Hack is 100% guaranteed & 2x moneh!\n"
        f"[bold green][3] Kernel Snapshot[/bold green] ({snap_status}) — Restore Server HP to 100% for free.\n"
        f"[bold dim][4] Back to console[/bold dim]",
        border_style="cyan"
    ))

    choice = Prompt.ask("Select ability", choices=["1", "2", "3", "4"], show_choices=False)

    if choice == "1":
        if cd["emp"] == 0:
            threat = state["current_threat"]
            cd["emp"] = 3
            state["blocked"] += 1
            state["wave"] += 1
            state["current_threat"] = get_next_threat(state["wave"])
            play_sfx("counter_win")
            state["last_log"] = f"[bold cyan]EMP SHOCKWAVE! Neutralised {threat['name']} (0 DMG) and advanced wave![/bold cyan]"
        else:
            state["last_log"] = f"[red]EMP Shockwave recharging ({cd['emp']} waves left)![/red]"

    elif choice == "2":
        if cd["trace"] == 0:
            cd["trace"] = 4
            state["guarenteed_counter"] = True
            play_sfx("upgrade")
            state["last_log"] = "[bold magenta]Overclocked Trace Active! Next Counter-Hack is 100% guaranteed and 2x $![/bold magenta]"
        else:
            state["last_log"] = f"[red]Overclocked Trace recharging ({cd['trace']} waves left)![/red]"

    elif choice == "3":
        if cd["snap"] == 0:
            cd["snap"] = 5
            state["hp"] = state["max_hp"]
            play_sfx("upgrade")
            state["last_log"] = "[bold green]Kernel Snapshot Restored! Server HP back to 100%[/bold green]"
        else:
            state["last_log"] = f"[red]Kernel Snapshot recharging ({cd['snap']} waves left)![/red]"
                  
def render_dashboard(state: dict, animate: bool = True):
     console.clear()
     if state["wave"] % 5 == 0:
          console.print(Panel(
               f"[bold red]⚠ Warning: Boss Wave! {state['wave']} INCOMING -- {state['current_threat']['name']} ⚠[/bold red]",
               border_style="bold red"
          ))
     threat = state["current_threat"]
     scaled_dmg = int(threat["damage"] * state["dmg_mult"])

     header = Panel(
          f" [bold cyan]netguard: cyber defense tycoon [/bold cyan] [{state['mode']}] |  "
          f"Wave: [bold yellow]{state['wave']}[/bold yellow]  |  "
          f"Credits: [bold green]${state['credits']}[/bold green]  |  "
          f"Server HP: [bold red]{state['hp']}/{state['max_hp']}[/bold red]",
          box=box.DOUBLE,
          style="white on black"
          
     )

     stats_table= Table(show_header=False, box=box.SIMPLE)
     stats_table.add_row("[bold]RACK TIER:[/bold]", f"level{state['rack_level']}")
     stats_table.add_row("[bold]FIREWALL Lvl:[/bold]",f"Lv.{state['firewall']}")
     stats_table.add_row("[bold]MINING SCRIPT:[/bold]", f"+${state['passive_income']}/wave")
     stats_table.add_row("[bold]THREATS BLOCKED:[/bold]", str(state["blocked"]))
     stats_table.add_row("[bold]ALL-TIME BEST:[/bold]", f"[bold yellow]Wave{state['best_wave']}[/bold yellow]")
     phase_tag = f" [Phase {threat.get('phases', 1)} left]" if threat.get("phases", 1) > 1 else ""
     stats_table.add_row("[bold]INCOMING ATTACK:[/bold]", f"[bold red]{threat['name']}{phase_tag} ({scaled_dmg} DMG)[/bold red]")

     stats_panel = Panel(
          stats_table,
          title="[bold green]SYSTEM TELEMETRY[/bold green]",
          border_style="green",
          width=44
     )

     rack_panel = Panel(
          get_server_art(state["rack_level"], state["hp"]),
          title="[bold cyan]DATA CENTER HARDWARE[/bold cyan]",
          border_style="cyan",
          width=36
     )

     log_panel = Panel(
          state["last_log"],
          title="[bold yellow]SECURITY EVENT LOG[/bold yellow]",
          border_style="yellow",
          width=42
     )

     manual_panel = Panel(
          "[bold underline]How To Defend[/bold underline]\n"
          "[bold cyan][D]efend:[/bold cyan] Firewall blocks (lv x 5) DMG + safe $.\n"
          "[bold magenta][C]ounter-Hack:[/bold magenta] 50% chance for 0 DMG and 1.5x $, else full DMG!\n"
          "[bold cyan][A]bilities:[/bold cyan] EMP, Overclock Trace, or full heal!\n"
          "[bold green][R]epair ($40): [/bold green] restores +30 Server HP.\n"
          "[bold yellow][S]hop:[/bold yellow] Upgrade Rack, FireWall, or Minig Script!\n"
          "[bold red]GOAL:[/bold red] Survive waves! Bosses spawn every 5 waves!",
          title = "[bold magenta]OPS MANUAL[/bold magenta]",
          border_style="magenta",
          width=52
     )
     if not animate:
          console.print(header)
          console.print(Columns([stats_panel, rack_panel , log_panel,manual_panel]))
          return

     stages = [
          Group(header),
          Group(header, Columns([stats_panel])),
          Group(header, Columns([stats_panel, rack_panel])),
          Group(header, Columns([stats_panel, rack_panel, log_panel])),
          Group(header, Columns([stats_panel, rack_panel, log_panel, manual_panel])),
     ]

     with Live(stages[0], console=console, refresh_per_second=20) as live:
          for stage in stages[1:]:
               time.sleep(0.14)
               live.update(stage)

def open_upgrade_shop(state: dict):
     console.print(Panel(
          f"[bold yellow]CYBER UPGRADE SHOP[/bold yellow]  |  Your credits: [bold green]${state['credits']}[/bold green]\n\n"
          f"[bold cyan][1]Upgrade Server Rack ($150)[/bold cyan] -- Current: Tier{state['rack_level']}/3 (+50 Max HP and full healing smsing)\n"
          f"[bold green][2]Upgrade Firewall ($80)[/bold green] -- Current: lv.{state['firewall']}(Blocks +5 more dmg per turn)\n"
          f"[bold magenta][3]Upgrade Mining Script ($100)[/bold magenta] -- Current: +${state['passive_income']}/wave (+15/wave)\n"
          f"[bold dim][4]Back to console[/bold dim]",
          border_style="yellow"
     ))

     choice = Prompt.ask(
          "Select upgrade",
          choices=["1","2","3","4"],
          show_choices=False
     )

     if choice == "1":
          if state["credits"] >= 150 and state["rack_level"] < 3:
               state["credits"] -= 150
               state["rack_level"] += 1
               state["max_hp"] += 50 
               state["hp"] = state["max_hp"]
               state["passive_income"] += 25
               play_sfx("upgrade")
               state["last_log"] = f"[bold cyan]Hardware upgraded to Rack Tier {state['rack_level']}![/bold cyan]"
          elif state["rack_level"] >= 3:
               state["last_log"] = "[yellow]Server Rack is already at maximum Quantum tier![/yellow]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $150 for rack upgrade.[/red]"

     elif choice == "2":
          if state["credits"] >= 80:
               state["credits"] -= 80
               state["firewall"] += 1 
               play_sfx("upgrade")
               state["last_log"] = f"[bold green]Firewall upgraded to Lv.{state['firewall']}(now blocks {state['firewall'] * 5} DMG)![/bold green]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $80 for Firewall upgrade.[/red]"

     elif choice == "3":
          if state["credits"] >= 100:
               state["credits"] -= 100
               state["passive_income"] += 15
               play_sfx("upgrade")
               state["last_log"] = f"[bold magenta]Mining Script upgraded! Now earning +${state['passive_income']}/wave![/bold magenta]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $100 for Mining upgrade.[/red]"

def open_profile_menu(records: dict):
     unlocked = set(records.get("badges", []))
     all_badges = [
          ("FIRST BLOOD", "Block your first cyber threat"),
          ("QUANTUM ARCHITECT", "Upgrade Server Rack to Tier 3"),
          ("BOSS SLAYER", "Survive past wave 5"),
          ("ELITER OPERATIVE", "Reach wave 10+ on Elite (Hardcore) mode"),
          
     ]

     badge_table = Table(title="[bold magenta]NETGUARD CAREER BADGES[/bold magenta]", box=box.ROUNDED)
     badge_table.add_column("Badge", style="bold cyan")
     badge_table.add_column("Status")
     badge_table.add_column("How to Unlock", style="dim")

     for name, desc in all_badges:
          status = "[bold green]UNLOCKED[/bold green]" if name in unlocked else "[bold red]LOCKED[/bold red]"
          badge_table.add_row(name, status, desc)

     console.print(Panel(
          f"[bold yellow]OPERATIVE CAREER RECORD[/bold yellow]\n"
          f"All-Time Best Wave: [bold cyan]Wave {records.get('best_wave', 1)}[/bold cyan]  |  "
          f"Career Threats Blocked: [bold green]{records.get('career_blocked')}",
          border_style="yellow"
     ))
     console.print(badge_table)
     Prompt.ask("\n[bold dim]Press Enter to return to console[/bold dim]", default="")

def main():
     records = load_records()
     diff = select_difficulty()

     state = {
          "mode": diff["label"],
          "wave": 1,
          "credits": diff["hp"],
          "hp": diff["hp"],
          "max_hp": diff["hp"],
          "dmg_mult": diff["dmg_mult"],
          "reward_mult": diff["reward_mult"],
          "rack_level": 1,
          "firewall": 1,
          "passive_income": 25,
          "blocked": 0,
          "best_wave": records["best_wave"],
          "cooldowns": {"emp": 0, "trace": 0, "snap": 0},
          "guarenteed_counter": False,
          "current_threat": get_next_threat(1),
          "last_log":f"[cyan]Booted in {diff['label']} clearance. All parts monitored.[/cyan]"
     }

     first_render  = True

     while state["hp"] > 0:
          render_dashboard(state)
          first_render = False

          action = Prompt.ask(
               "\n[bold white]Command[/bold white] ([bold cyan]D[/bold cyan]efend / [bold magenta]C[/bold magenta]ounter-Hack / [bold cyan]A[/bold cyan]bilities / [bold green]R[/bold green]epair [$40] / [bold yellow]S[/bold yellow]hop / [bold yellow]P[/bold yellow]rofile / [bold dim]Q[/bold dim]uit)",
                choices=["d","c","a","r","s","p","q","D","C","A","R","S","P","Q"],
                show_choices=False
          ).lower()

          if action == "q":
               console.print("\n[yellow]Shutting down netguard console...[/yellow]")
               break

          elif action == "d":
              threat = state["current_threat"]
              scaled_dmg = int(threat["damage"] * state["dmg_mult"])
              blocked_dmg = (state["firewall"] * 5) // 2 if threat.get("trait") == "STEALTH" else state["firewall"] * 5
              dmg_taken = max(0, scaled_dmg - blocked_dmg)

              if threat.get("phases", 1) > 1:
                      threat["phases"] -= 1
                      state["hp"] -= dmg_taken
                      play_sfx("damage")
                      state["last_log"] = f"[bold yellow] Boss Shield Broken! Took {dmg_taken} DMG - 1 phase left on {threat['name']}![/bold yellow]"
              else:
                    reward = int(((threat["reward"] // 2) + state["passive_income"]) * state["reward_mult"])
                    state["hp"] -= dmg_taken
                    state["credits"] += reward
                    state["blocked"] += 1
                    state["wave"] += 1
                    tick_cooldowns(state)
                    state["current_threat"] = get_next_threat(state["wave"])
                    play_sfx("damage" if dmg_taken > 0 else "defend")
                    event_msg = trigger_random_event(state)
                    state["last_log"] = f"[cyan]Defended {threat['name']}! Took{dmg_taken} DMG, earned +${reward}.[/cyan]{event_msg}"
              
          elif action == "s":
               open_upgrade_shop(state)
                
          elif action == "c":
               threat = state["current_threat"]
               if state["guarenteed_counter"] or random.choice([True, False]):
                    mult = 2.0 if state ["guarenteed_counter"] else 1.5
                    state["guarenteed_counter"] = False
                    reward = int(((threat["reward"] * mult) + state["passive_income"]) * state["reward_mult"])
                    state["credits"] += reward
                    state["blocked"] += 1 
                    state["wave"] += 1 
                    tick_cooldowns(state)
                    state["current_threat"] = get_next_threat(state["wave"])
                    play_sfx("counter_win")
                    event_msg = trigger_random_event(state)
                    state["last_log"] = f"[bold green]COUNTER-HACK SUCCESS! Blocked {threat['name']} (0 DMG) and stole +${reward}![/bold green]{event_msg}"

               else:
                    scaled_dmg = int(threat["damage"] * state["dmg_mult"])
                    state["hp"] -= scaled_dmg
                    leech_msg = ""
                    if threat.get("trait") == "LEECH":
                         stolen = min(state["credits"], 25)
                         state["credits"] -= stolen
                         leech_msg = f"[bold red]Leeched -${stolen} credits![/bold red]"
                    play_sfx("damage")
                    state["last_log"] = f"[bold red]COUNTER-HACK FAILED bro! Took Full {scaled_dmg} DMG from{threat['name']}![/bold red]"

          elif action == "r":
             if state["credits"] >= 40 and state["hp"] < state["max_hp"]:
                  state["credits"] -= 40
                  state["hp"] = min(state["max_hp"], state["hp"] + 30)
                  leech_msg =""
                  if state["current_threat"].get("trait") == "LEECH":
                       stolen = min(state["credits"], 25)
                       state["credits"] -= stolen
                       leech_msg = f" [bold red]({state['current_threat']['name']} leeched -${stolen}!)[/bold red]"
                  play_sfx("upgrade")
                  state["last_log"] = "[green]Emergency patch applied! Restored +30 Server HP.[/green]"
             elif state["hp"] >= state["max_hp"]:
                  state["last_log"] = "[yellow]Server HP is already at 100%![/yellow]"
             else:
                  state["last_log"] = "[red]Insufficient credits! U Need $40 to repair.[/red]"

          elif action == "a":
               open_abilities_menu(state)

          elif action =="p":
               open_profile_menu(records)

     if state["hp"] <= 0:
          play_sfx("gameover")
          if state["wave"] > records["best_wave"]:
               records["best_wave"] = state["wave"]
          records["career_blocked"] += state["blocked"]
          badges = update_badges(state, records)
          save_records(records)

          badge_text = ",". join(badges) if badges else "None yet"
          console.print(Panel(
               f"[bold red]CRITICAL BREACH -- Server Destroyed bro![/bold red]\n"
               f"Waves Survived:[bold yellow]{state['wave']}[/bold yellow]  |  "
               f"Threats Blocked:[bold green]{state['blocked']}[/bold green] (Career Total: [bold green]{records['career_blocked']}[/bold green])\n"
               f"Unlocked Badges: [bold magenta]{badge_text}[/bold magenta]",
               border_style="red"
          ))
          input("\nPress Enter to exit...")

if __name__=="__main__":
     main()