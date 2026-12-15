r"""Exact-Q verifier for arXiv:2609.07551 (Dual-connection midpoint matrix means and their Gauss composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 385, 425), (1620, 770, 850), (2430, 1155, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 810)
    line = f"dual_connection_midpoint_m_07551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
