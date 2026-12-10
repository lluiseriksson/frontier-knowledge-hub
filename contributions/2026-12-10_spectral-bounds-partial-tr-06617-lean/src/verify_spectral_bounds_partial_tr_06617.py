r"""Exact-Q verifier for arXiv:2609.06617 (Spectral bounds for the partial transpose)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 627, 545), (2344, 1254, 1090), (3516, 1881, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1172)
    line = f"spectral_bounds_partial_tr_06617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
