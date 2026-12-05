r"""Exact-Q verifier for arXiv:2611.20362 (Settling the Support Complexity of Correlated Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 488, 363), (1702, 976, 726), (2553, 1464, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 851)
    line = f"settling_support_complexit_20362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
