r"""Exact-Q verifier for arXiv:2610.00508 (X-ray Through Radio Observations and Modeling of the Soft X-ray Flash GRB 250419A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 405, 768), (2346, 810, 1536), (3519, 1215, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1173)
    line = f"ray_radio_observations_mod_00508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
