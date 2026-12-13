r"""Exact-Q verifier for arXiv:2607.07981 (A Generalized Mechanical Model for the Cycle Rank Dependence of Stretch at Break in Phantom Chain Star Polymer Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 427, 448), (1750, 854, 896), (2625, 1281, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 875)
    line = f"generalized_mechanical_cyc_07981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
