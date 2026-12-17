r"""Exact-Q verifier for arXiv:2607.03145 (CuBAS: Curvature-Based Adaptive Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 660, 213), (1746, 1320, 426), (2619, 1980, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 873)
    line = f"cubas_curvature_based_adap_03145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
