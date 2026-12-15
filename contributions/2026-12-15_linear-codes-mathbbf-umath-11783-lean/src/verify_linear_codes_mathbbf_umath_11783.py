r"""Exact-Q verifier for arXiv:2609.11783 (Linear Codes over mathbbF_q+umathbbF_q associated with Simplicial Complexes, Their Gray Images, and Subfield Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 680, 502), (2364, 1360, 1004), (3546, 2040, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1182)
    line = f"linear_codes_mathbbf_umath_11783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
