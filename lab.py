"""Reproduce a schema mismatch in a local mock equipment service."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def start(config):
    settings = json.loads(Path(config).read_text())
    print("INFO EQ-01 service=v2 schema=" + str(settings.get("schema")))
    if settings.get("schema") != 2:
        print("ERROR CONFIG_SCHEMA expected=2")
        return 2
    if settings.get("mode") != "simulation":
        print("ERROR INVALID_MODE expected=simulation")
        return 3
    print("INFO EQ-01 READY")
    return 0


def probe(config):
    result = subprocess.run([sys.executable, __file__, "--start", str(config)],
                            capture_output=True, text=True)
    log = result.stdout + result.stderr
    errors = [line for line in log.splitlines() if line.startswith("ERROR ")]
    healthy = result.returncode == 0 and "INFO EQ-01 READY" in log and not errors
    return healthy, errors, log


def demo(folder):
    folder.mkdir(parents=True, exist_ok=True)
    report = ["# EQ-01 startup investigation", ""]
    states = []
    for label, schema in [("baseline", 2), ("regression", 1), ("recovery", 2)]:
        path = folder / (label + ".json")
        path.write_text(json.dumps(dict(schema=schema, mode="simulation")))
        ok, errors, log = probe(path)
        (folder / (label + ".log")).write_text(log)
        print(label, log, sep="\n")
        states.append(ok)
        report.append(f"- {label}: " + ("READY" if ok else str(errors)))
    verified = states == [True, False, True] and "ERROR CONFIG_SCHEMA" in (
        folder / "regression.log").read_text()
    report.append("\n" + ("Verified: v2 rejected schema 1. Restoring schema 2 recovered startup."
                          if verified else "Unexpected result. Inspect logs before closing."))
    (folder / "incident.md").write_text("\n".join(report))
    return 0 if verified else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=Path)
    parser.add_argument("--out", type=Path, default=Path("run"))
    args = parser.parse_args()
    sys.exit(start(args.start) if args.start else demo(args.out))
