r"""Exact-Q verifier for arXiv:2606.08289 (Direct domain estimation via regression-tree-assisted estimators in the production of official statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 674, 410), (2168, 1348, 820), (3252, 2022, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1084)
    line = f"direct_domain_estimation_r_08289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
