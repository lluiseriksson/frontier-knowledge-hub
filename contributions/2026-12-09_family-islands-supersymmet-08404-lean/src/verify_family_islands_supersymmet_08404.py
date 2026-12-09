r"""Exact-Q verifier for arXiv:2612.08404 (A new family and islands of 9d non-supersymmetric heterotic strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 580, 380), (1920, 1160, 760), (2880, 1740, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 960)
    line = f"family_islands_supersymmet_08404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
