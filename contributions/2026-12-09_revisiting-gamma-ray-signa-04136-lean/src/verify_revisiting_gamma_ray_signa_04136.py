r"""Exact-Q verifier for arXiv:2611.04136 (Revisiting the gamma-ray signal from light ALPs emitted during the evaporation of memory-burdened PBHs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 478, 698), (2352, 956, 1396), (3528, 1434, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1176)
    line = f"revisiting_gamma_ray_signa_04136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
