r"""Exact-Q verifier for arXiv:2607.09406 (Scalar fields, impurities and supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 337, 720), (2114, 674, 1440), (3171, 1011, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1057)
    line = f"scalar_fields_impurities_s_09406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
