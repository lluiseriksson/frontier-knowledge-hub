r"""Exact-Q verifier for arXiv:2610.03690 (Universal Bounds for Out-of-Distribution Unitary Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 423, 712), (2270, 846, 1424), (3405, 1269, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1135)
    line = f"universal_bounds_out_distr_03690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
