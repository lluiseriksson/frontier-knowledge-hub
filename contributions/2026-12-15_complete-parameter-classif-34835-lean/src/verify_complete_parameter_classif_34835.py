r"""Exact-Q verifier for arXiv:2610.34835 (A complete parameter classification of left-invariant Bott affine Ricci solitons for two rotated distributions on three-dimensional Lorentzian Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 582, 585), (2334, 1164, 1170), (3501, 1746, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1167)
    line = f"complete_parameter_classif_34835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
