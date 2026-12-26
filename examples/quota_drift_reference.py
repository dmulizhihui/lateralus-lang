#!/usr/bin/env python3
"""Reference implementation for the Lateralus quota-drift example."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    namespace: str
    cpu_used: float
    cpu_quota: float
    memory_used: float
    memory_quota: float


def parse(rows: list[str]) -> list[Snapshot]:
    result: list[Snapshot] = []
    for row in rows:
        parts = [part.strip() for part in row.split(",")]
        if len(parts) != 5:
            continue
        result.append(Snapshot(parts[0], *(float(value) for value in parts[1:])))
    return result


def summarize(rows: list[Snapshot]) -> list[str]:
    report: list[str] = []
    for item in rows:
        if item.cpu_quota <= 0 or item.memory_quota <= 0:
            report.append(f"{item.namespace}: invalid zero quota")
            continue
        cpu = item.cpu_used / item.cpu_quota
        memory = item.memory_used / item.memory_quota
        peak = max(cpu, memory)
        state = "critical" if peak >= 0.90 else "watch" if peak >= 0.70 else "healthy"
        report.append(f"{item.namespace}: {state} cpu={cpu:.2f} memory={memory:.2f}")
    return report


def main() -> None:
    snapshot = [
        "payments,72,100,45,100",
        "search,91,100,80,100",
        "batch,10,0,20,100",
        "broken,1,2,3",  # malformed rows are ignored
    ]
    for line in summarize(parse(snapshot)):
        print(line)


if __name__ == "__main__":
    main()
