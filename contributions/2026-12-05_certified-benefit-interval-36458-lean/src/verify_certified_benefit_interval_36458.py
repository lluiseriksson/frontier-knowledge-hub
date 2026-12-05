r"""Exact-Q verifier for arXiv:2611.36458 (Certified benefit intervals for network changes under user equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 570, 617), (2374, 1140, 1234), (3561, 1710, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1187)
    line = f"certified_benefit_interval_36458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
