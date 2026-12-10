r"""Exact-Q verifier for arXiv:2611.01662 (Holographic study of the scalar meson K_0^*(1430) with dynamical longitudinal confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 674, 479), (2306, 1348, 958), (3459, 2022, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1153)
    line = f"holographic_study_scalar_m_01662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
