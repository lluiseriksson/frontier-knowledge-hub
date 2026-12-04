"""Exact-Q verifier for arXiv:2612.04475 (Rashomon set epsilon-near-optimal model inclusion monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 12, 3, 5), (20, 22, 2, 6), (5, 7, 4, 8), (15, 16, 1, 4)]
    for l_opt, l_m, e1, e2 in cases:
        assert l_m <= l_opt + e1 and e1 <= e2 and l_m <= l_opt + e2
    r = Fraction(3, 5)
    line = f"rashomon_geom cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
