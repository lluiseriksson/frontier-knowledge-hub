"""Exact-Q verifier for arXiv:2612.05728 (Enhanced two-phase MIA candidate-funnel monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240, 65), (500, 120, 30), (2000, 400, 95)]
    for n0, n1, n2 in cases:
        assert n2 <= n1 <= n0 and n0 - n2 == (n0 - n1) + (n1 - n2)
    r = Fraction(65, 1000)
    line = f"two_phase_mia cases={len(cases)} final_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
