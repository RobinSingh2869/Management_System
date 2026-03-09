import subprocess
import os

repo_url = "https://github.com/RobinSingh2869/Management_System.git"
cwd = r"c:\Users\Robin Singh\OneDrive\Desktop\management-system-pbl-main (1)\management-system-pbl-main"

def run_command(cmd):
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
    else:
        print(result.stdout)
    return result.returncode

commands = [
    ["git", "init"],
    ["git", "config", "user.email", "you@example.com"],
    ["git", "config", "user.name", "Your Name"],
    ["git", "add", "."],
    ["git", "commit", "-m", "Initial commit"],
    ["git", "branch", "-M", "main"],
    ["git", "remote", "add", "origin", repo_url],
    ["git", "push", "-u", "origin", "main"]
]

for cmd in commands:
    if run_command(cmd) != 0:
        # If remote already exists, try to set-url
        if cmd[1] == "remote" and "already exists" in str(cmd):
             run_command(["git", "remote", "set-url", "origin", repo_url])
             continue
        # Don't stop for all errors, but capture them
        pass

print("Script finished.")
