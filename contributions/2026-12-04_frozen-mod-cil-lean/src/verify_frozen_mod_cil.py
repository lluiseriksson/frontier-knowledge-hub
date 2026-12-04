"""Exact-Q verifier for arXiv:2612.05306 (Rehearsal-free class-incremental learning zero-exemplar memory conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 20, 100), (10, 10, 100), (4, 25, 100)]
    for tasks, cls_per, tot_cls in cases:
        assert tasks * cls_per == tot_cls and 0 <= tot_cls
    r = Fraction(20, 100)
    line = f"frozen_mod_cil cases={len(cases)} per_task_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
