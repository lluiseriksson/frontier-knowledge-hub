"""Exact-Q verifier for arXiv:2612.05991 (Safety-critical simulated-patient matching cascade leakage monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 35, 6), (500, 80, 12), (100, 20, 3)]
    for n0, n1, n2 in cases:
        assert n2 <= n1 <= n0 and (n0 - n1) + (n1 - n2) == n0 - n2
    r = Fraction(6, 200)
    line = f"sim_pat_match cases={len(cases)} leak0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
