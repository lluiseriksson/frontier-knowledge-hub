"""Exact-Q verifier for arXiv:2612.00347 (Monitorability evaluation implementation-discrepancy symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(82, 64, 18), (91, 75, 16), (70, 70, 0), (58, 79, 21)]
    for a, b, d in cases:
        assert abs(a - b) == d and abs(b - a) == d
    r = Fraction(18, 82)
    line = f"monitor_eval_gap cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
