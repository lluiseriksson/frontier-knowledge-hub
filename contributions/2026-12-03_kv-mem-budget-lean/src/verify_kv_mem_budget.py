#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02487 (Write-Return-Reserve KV memory budget)."""
import hashlib
from fractions import Fraction

def main() -> None:
    budget_pages = 16384
    l_max = 2048
    active = [320, 512, 192, 640, 256, 384]
    static_commit = len(active) * l_max
    ondemand_commit = sum(active)
    headroom = sum(l_max - x for x in active)
    assert ondemand_commit + headroom == static_commit
    avg_len = Fraction(sum(active), len(active))
    static_conc = budget_pages // l_max
    dyn_conc = int(Fraction(budget_pages, 1) // avg_len)
    assert dyn_conc >= static_conc
    assert static_conc == 8 and dyn_conc == 42
    lines = [
        f"static={static_commit} ondemand={ondemand_commit} headroom={headroom}",
        f"avg_len={avg_len} static_conc={static_conc} dyn_conc={dyn_conc}",
    ]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
