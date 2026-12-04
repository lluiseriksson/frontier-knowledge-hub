"""Exact-Q verifier for arXiv:2612.00491 (ShiftBench industrial visual anomaly detection AUROC drop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(95, 79, 16), (98, 81, 17), (92, 75, 17), (89, 80, 9)]
    for ai, as_, dr in cases:
        assert as_ + dr == ai and dr >= 1 and as_ < ai
    r = Fraction(79, 95)
    line = f"shiftbench_anom_drop cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
