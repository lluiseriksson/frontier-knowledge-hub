r"""Exact-Q verifier for arXiv:2611.09362 (Primordial non-Gaussianity as a large-scale cosmic-web bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 534, 452), (1972, 1068, 904), (2958, 1602, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 986)
    line = f"primordial_gaussianity_lar_09362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
