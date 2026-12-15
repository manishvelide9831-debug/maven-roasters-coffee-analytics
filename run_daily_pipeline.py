import subprocess
import sys
from datetime import datetime
from pathlib import Path

log_file = Path("logs/scheduled_pipeline.log")
log_file.parent.mkdir(exist_ok=True)

steps = [
    [sys.executable, "create_medallion.py"],
    [sys.executable, "test_medallion.py"],
]

with log_file.open("a", encoding="utf-8") as log:
    log.write(f"\nRun started {datetime.now().isoformat(timespec='seconds')}\n")
    for step in steps:
        log.write(f"Running {' '.join(step)}\n")
        result = subprocess.run(
            step,
            capture_output=True,
            text=True,
            check=False,
        )
        log.write(result.stdout)
        log.write(result.stderr)
        log.write(f"Exit code {result.returncode}\n")
        print(" ".join(step), "exit code", result.returncode)
        if result.returncode != 0:
            log.write("Run failed\n")
            raise SystemExit(result.returncode)
    log.write("Run completed successfully\n")

print("Scheduled pipeline run completed successfully")