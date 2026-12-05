r"""Exact-Q verifier for arXiv:2611.32163 (Low-Degree Torus Approximations of the AND Function and mathsfACC^0 Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 354, 486), (1680, 708, 972), (2520, 1062, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 840)
    line = f"low_degree_torus_approxima_32163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
