import time 
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.prompt import Prompt
from rich import box 

console = Console()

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

     stats_panel = Panel(
          stats_table,
          title="[bold green]SYSTEM TELEMETRY[/bold green]",
          border_style="green",
          width=42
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

     console.print(Columns([stats_panel, rack_panel , log_panel]))

def main():
     state = {
          "wave": 1,
          "credits": 100,
          "hp": 100,
          "max_hp": 100,
          "rack_level": 1,
          "firewall": 1,
          "passive_income": 25,
          "blocked": 0,
          "last_log":"[cyan]Sytem Booted. All parts monitored and ready.[/cyan]"
     }

     while state["hp"] > 0:
          render_dashboard(state)

          action = Prompt.ask(
               "\n[bold white]Command[/bold white] ([bold cyan]N[/bold cyan]ext Wave / [bold green]M[/bold green]ine Credits / [bold yellow]U[/bold yellow]pgrade Rack[$150] / [bold dim]Q[/bold dim]uit)",
                choices=["n","m","u","q","N","M","U","Q"],
                show_choices=False
          ).lower()

          if action == "q":
               console.print("\n[yellow]SHutting down netguard console...[/yellow]")
               break
          elif action == "m":
               earned = state["passive_income"]
               state["credits"] += earned
               state["last_log"] = f"[green]Mining Script Executed! earned +${earned} credits.[/green]"
          elif action == "u":
               if state["credits"] >= 150 and state["rack_level"] < 3:
                    state["credits"] -= 150
                    state["rack_level"] += 1
                    state["max_hp"] += 50
                    state["hp"] = state["max_hp"]
                    state["passive_income"] += 25
                    state["last_log"] = f"[bold cyan]Hardware upgraded to Rack Tier {state['rack_level']}![/bold cyan]"
               elif state["rack_level"] >= 3 :
                    state["last_log"] = "[yellow]Server Rack is already at maximum Quantum tier![/yellow]"
               else:
                    state["last_log"] = "[red]Insufficient credits! Need $150 to upgrade rack.[/red]"
          elif action == "n":
               state["wave"] += 1 
               state["credits"] += state["passive_income"]
               state["last_log"] = f"[yellow]Wave{state['wave']} cleared! Passive mining yielded +${state['passive_income']}.[/yellow]"

if __name__=="__main__":
     main()
               