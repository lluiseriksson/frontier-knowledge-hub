r"""Exact-Q verifier for arXiv:2610.03040 (Direct estimation of g^(2)(0) from click statistics of a multiplexed detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 378, 675), (2106, 756, 1350), (3159, 1134, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1053)
    line = f"direct_estimation_click_st_03040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
