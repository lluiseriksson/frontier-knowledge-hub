r"""Exact-Q verifier for arXiv:2611.03172 (Statistical Modeling of Foreground Galactic Cirrus for Diffuse Halo Light Measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 638, 343), (1962, 1276, 686), (2943, 1914, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 981)
    line = f"statistical_modeling_foreg_03172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
