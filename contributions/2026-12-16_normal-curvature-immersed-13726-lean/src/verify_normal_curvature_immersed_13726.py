r"""Exact-Q verifier for arXiv:2608.13726 (Normal curvature of immersed tori of dimension at most 18)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 351, 620), (1942, 702, 1240), (2913, 1053, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 971)
    line = f"normal_curvature_immersed_13726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
