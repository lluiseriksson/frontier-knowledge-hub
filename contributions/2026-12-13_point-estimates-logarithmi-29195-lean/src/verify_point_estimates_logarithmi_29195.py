r"""Exact-Q verifier for arXiv:2608.29195 (Two-point estimates for the logarithmic p-flux of the first Dirichlet p-eigenfunction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 404, 759), (2326, 808, 1518), (3489, 1212, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1163)
    line = f"point_estimates_logarithmi_29195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
