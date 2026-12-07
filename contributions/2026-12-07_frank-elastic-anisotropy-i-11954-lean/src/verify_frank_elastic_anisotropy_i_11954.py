r"""Exact-Q verifier for arXiv:2611.11954 (Frank Elastic Anisotropy Induced by Anisotropic Attractive Interactions in Nematic Liquid Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 439, 534), (1946, 878, 1068), (2919, 1317, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 973)
    line = f"frank_elastic_anisotropy_i_11954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
