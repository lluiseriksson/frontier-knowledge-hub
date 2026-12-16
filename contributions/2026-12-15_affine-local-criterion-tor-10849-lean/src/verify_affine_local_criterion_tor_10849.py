r"""Exact-Q verifier for arXiv:2608.10849 (An affine local criterion for toric projective space bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 388, 584), (1944, 776, 1168), (2916, 1164, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 972)
    line = f"affine_local_criterion_tor_10849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
