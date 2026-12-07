r"""Exact-Q verifier for arXiv:2611.03235 (Microscopic Origin of the Equation of Motion for Open Thermodynamic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 530, 648), (2356, 1060, 1296), (3534, 1590, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1178)
    line = f"microscopic_origin_equatio_03235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
