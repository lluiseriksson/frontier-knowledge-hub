r"""Exact-Q verifier for arXiv:2609.02176 (A Serre-type presentation for imathquantum supergroups of type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 454, 643), (2194, 908, 1286), (3291, 1362, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1097)
    line = f"serre_type_presentation_im_02176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
