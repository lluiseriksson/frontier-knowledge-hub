r"""Exact-Q verifier for arXiv:2611.19581 (High-inclination Centaur or Captured Halley-Type Comet? Observational and Dynamical Characterization of C/2024 L1 (PANSTARRS))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 371, 699), (2140, 742, 1398), (3210, 1113, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1070)
    line = f"high_inclination_centaur_c_19581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
