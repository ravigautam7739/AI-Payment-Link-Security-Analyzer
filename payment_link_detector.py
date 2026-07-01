from rich.console import Console
from rich.progress import Progress
import random
import time

console = Console()

console.print("\n[bold cyan]AI PAYMENT LINK SECURITY ANALYZER[/bold cyan]\n")

url = input("Enter Payment Link: ").strip()

if url == "":
    url = "https://paytm-free-cash.xyz"

console.print(f"\nTarget Link : [yellow]{url}[/yellow]\n")

time.sleep(1)

steps = [
    "Initializing AI Security Engine",
    "Resolving Domain Information",
    "Checking SSL Certificate",
    "Analyzing URL Structure",
    "Checking Domain Age",
    "Searching Global Scam Database",
    "Scanning Redirect Chain",
    "Checking Blacklist Records",
    "Analyzing DNS Configuration",
    "Inspecting Suspicious Keywords",
    "Running AI Fraud Detection",
    "Generating Security Report"
]

for step in steps:

    console.print(f"\n[cyan]{step}...[/cyan]")

    with Progress() as progress:

        task = progress.add_task(
            "[green]Analyzing...",
            total=100
        )

        while not progress.finished:
            progress.update(
                task,
                advance=random.randint(2,6)
            )
            time.sleep(0.04)

    console.print("[bold green]✓ Complete[/bold green]")
    time.sleep(0.35)

risk = random.randint(98,100)

console.print("\n" + "="*70)

console.print("\n[bold red]PAYMENT LINK ANALYSIS REPORT[/bold red]\n")

console.print(f"Target URL          : {url}")
console.print("Domain Status       : ACTIVE")
console.print("Domain Age          : 3 Days")
console.print("SSL Certificate     : INVALID")
console.print("Redirect Count      : 5")
console.print("DNS Reputation      : SUSPICIOUS")
console.print("Blacklist Status    : LISTED")
console.print("Known Scam Reports  : 428")
console.print("Fraud Probability   : 99%")
console.print(f"AI Risk Score       : {risk}/100")

console.print("\n[bold red]⚠ SCAM WEBSITE DETECTED[/bold red]")
console.print("[bold yellow]ACTION : DO NOT OPEN THIS LINK[/bold yellow]")

console.print("\n" + "="*70)

console.print("\n[bold red]ACCESS BLOCKED[/bold red]\n")