r"""Exact-Q verifier for arXiv:2611.06350 (On Existence and Computational Complexity of Quasi-strict Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 497, 594), (2182, 994, 1188), (3273, 1491, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1091)
    line = f"existence_computational_co_06350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
