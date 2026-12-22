import subprocess
import sys
from pathlib import Path

game = Path(__file__).with_name("main.py")

processes = [
    subprocess.Popen([sys.executable, str(game), str(50 + i * 420), "15"])
    for i in range(15)
]

for p in processes:
    p.wait()