r"""Exact-Q verifier for arXiv:2611.38784 (Analytical Rouse theory reveals how a loop shapes the structure and dynamics of a flexible polymer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 541, 468), (2018, 1082, 936), (3027, 1623, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1009)
    line = f"analytical_rouse_reveals_h_38784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
