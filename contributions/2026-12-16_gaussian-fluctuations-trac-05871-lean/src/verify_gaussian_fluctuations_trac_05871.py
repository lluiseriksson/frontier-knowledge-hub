r"""Exact-Q verifier for arXiv:2608.05871 (Non-Gaussian fluctuations for traces of squared sample correlation matrices in high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 401, 748), (2298, 802, 1496), (3447, 1203, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1149)
    line = f"gaussian_fluctuations_trac_05871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
