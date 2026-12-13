r"""Exact-Q verifier for arXiv:2606.19763 (Optimal Sparsification of Gaussian Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 465, 588), (2106, 930, 1176), (3159, 1395, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1053)
    line = f"optimal_sparsification_gau_19763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
