import json
import os
import random
import time 
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.prompt import Prompt
from rich import box 

console = Console()
SAVE_FILE = "save.json"

THREATS = [
     {"name": "Phishing Bot","damage":15,"reward": 30},
     {"name": "DDoS Swarm", "damage": 25, "reward": 50},
     {"name": "Ransomeware Worm","damage": 35, "reward": 75},
     {"name": "Zero-Day Exploit","damage": 50, "reward": 110},
]

BOSS_THREATS = [
     {"name": "[BOSS] Hydra Botnet", "damage": 65, "reward": 200},
     {"name": "[BOSS] Quantum Ransomeware", "damage": 80, "reward": 275},
     {"name": "[BOSS]Omega Zaero-Day", "damage":95, "reward": 350},
]

def load_records() -> dict:
     if os.path.exists(SAVE_FILE):
         with open(SAVE_FILE, "r") as f:
               return json.load(f)
     return {"best_wave": 1, "career_blocked": 0}

def save_records(records: dict):
     with open (SAVE_FILE, "w") as f:
          json.dump(records, f, indent=4)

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

def get_next_threat(wave:int) -> dict:
     if wave % 5 == 0:
          return random.choice(BOSS_THREATS)
     return random.choice(THREATS)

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

def render_dashboard(state: dict):
     console.clear()
     threat = state["current_threat"]

     header = Panel(
          f" [bold cyan]netguard: cyber defense tycoon [/bold cyan]  |  "
          f"Wave: [bold yellow]{state['wave']}[/bold yellow]  |  "
          f"Credits: [bold green]${state['credits']}[/bold green]  |  "
          f"Server HP: [bold red]{state['hp']}/{state['max_hp']}[/bold red]",
          box=box.DOUBLE,
          style="white on black"
          
     )
     console.print(header)

     stats_table= Table(show_header=False, box=box.SIMPLE)
     stats_table.add_row("[bold]RACK TIER:[/bold]", f"level{state['rack_level']}")
     stats_table.add_row("[bold]FIREWALL Lvl:[/bold]",f"Lv.{state['firewall']}")
     stats_table.add_row("[bold]MINING SCRIPT:[/bold]", f"+${state['passive_income']}/wave")
     stats_table.add_row("[bold]THREATS BLOCKED:[/bold]", str(state["blocked"]))
     stats_table.add_row("[bold]ALL-TIME BEST:[/bold]", f"[bold yellow]Wave{state['best_wave']}[bold yellow]")
     stats_table.add_row("[bold]INCOMING ATTACK:[/bold]", f"[bold red]{threat['name']} ({threat['damage']} DMG)[/bold red]")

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
          "[bold green][R]epair ($40): [/bold green] restores +30 Server HP.\n"
          "[bold yellow][S]hop:[/bold yellow] Upgrade Rack, FireWall, or Minig Script!\n"
          "[bold red]GOAL:[/bold red] Survive waves! Bosses spawn every 5 waves!",
          title = "[bold magenta]OPS MANUAL[/bold magenta]",
          border_style="magenta",
          width=52
     )
     console.print(Columns([stats_panel, rack_panel , log_panel,manual_panel]))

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
               state["last_log"] = f"[bold cyan]Hardware upgraded to Rack Tier {state['rack_level']}![/bold cyan]"
          elif state["rack_level"] >= 3:
               state["last_log"] = "[yellow]Server Rack is already at maximum Quantum tier![/yellow]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $150 for rack upgrade.[/red]"

     elif choice == "2":
          if state["credits"] >= 80:
               state["credits"] -= 80
               state["firewall"] += 1 
               state["last_log"] = f"[bold green]Firewall upgraded to Lv.{state['firewall']}(now blocks {state['firewall'] * 5} DMG)![/bold green]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $80 for Firewall upgrade.[/red]"

     elif choice == "3":
          if state["credits"] >= 100:
               state["credits"] -= 100
               state["passive_income"] += 15
               state["last_log"] = f"[bold magenta]Mining Script upgraded! Now earning +${state['passive_income']}/wave![/bold magenta]"
          else:
               state["last_log"] = "[red]Insufficient credits! Need $100 for Mining upgrade.[/red]"

def main():
     records = load_records()

     state = {
          "wave": 1,
          "credits": 100,
          "hp": 100,
          "max_hp": 100,
          "rack_level": 1,
          "firewall": 1,
          "passive_income": 25,
          "blocked": 0,
          "best_wave": records["best_wave"],
          "current_threat": get_next_threat(1),
          "last_log":"[cyan]Sytem Booted. All parts monitored and ready.[/cyan]"
     }

     while state["hp"] > 0:
          render_dashboard(state)

          action = Prompt.ask(
               "\n[bold white]Command[/bold white] ([bold cyan]D[/bold cyan]efend / [bold magenta]C[/bold magenta]ounter-Hack / [bold green]R[/bold green]epair [$40] / [bold yellow]S[/bold yellow]hop / [bold dim]Q[/bold dim]uit)",
                choices=["d","c","r","s","q","D","C","R","S","Q"],
                show_choices=False
          ).lower()

          if action == "q":
               console.print("\n[yellow]Shutting down netguard console...[/yellow]")
               break
          elif action == "d":
              threat = state["current_threat"]
              blocked_dmg = state["firewall"] * 5
              dmg_taken = max(0, threat["damage"] - blocked_dmg)
              reward = (threat["reward"] // 2) + state["passive_income"]
              state["hp"] -= dmg_taken
              state["credits"] += reward 
              state["blocked"] += 1
              state["wave"] += 1 
              state["current_threat"] = get_next_threat(state["wave"])
              event_msg = trigger_random_event(state)
              state["last_log"] = f"[cyan]Defended {threat['name']}! Took{dmg_taken} DMG, earned +${reward}.[/cyan]{event_msg}"
              
          elif action == "s":
               open_upgrade_shop(state)
                
          elif action == "c":
               threat = state["current_threat"]
               if random.choice([True,False]):
                    reward = int(threat["reward"] *1.5) + state["passive_income"]
                    state["credits"] += reward
                    state["blocked"] += 1 
                    state["wave"] += 1 
                    state["current_threat"] = get_next_threat(state["wave"])
                    event_msg = trigger_random_event(state)
                    state["last_log"] = f"[bold green]COUNTER-HACK SUCCESS! Blocked {threat['name']} (0 DMG) and stole +${reward}![/bold green]{event_msg}"
               else:
                    state["hp"] -= threat["damage"]
                    state["last_log"] = f"[bold red]COUNTER-HACK FAILED bro! Took Full {threat['damage']} DMG from{threat['name']}![/bold red]"
          elif action == "r":
             if state["credits"] >= 40 and state["hp"] < state["max_hp"]:
                  state["credits"] -= 40
                  state["hp"] = min(state["max_hp"], state["hp"] + 30)
                  state["last_log"] = "[green]Emergency patch applied! Restored +30 Server HP.[/green]"
             elif state["hp"] >= state["max_hp"]:
                  state["last_log"] = "[yellow]Server HP is already at 100%![/yellow]"
             else:
                  state["last_log"] = "[red]Insufficient credits! U Need $40 to repair.[/red]"
                
     if state["hp"] <= 0:
          if state["wave"] > records["best_wave"]:
               records["best_wave"] = state["wave"]
          records["career_blocked"] += state["blocked"]
          save_records(records)

          console.print(Panel(
               f"[bold red]CRITICAL BREACH -- Server Destroyed bro![/bold red]\n"
               f"Waves Survived:[bold yellow]{state['wave']}[/bold yellow]  |  "
               f"Threats Blocked:[bold green]{state['blocked']}[/bold green]",
               border_style="red"
          ))
          input("\nPress Enter to exit...")

if __name__=="__main__":
     main()         