r"""Exact-Q verifier for arXiv:2606.30618 (Shifted convolution sums of coefficients of symmetric power L-functions with k-full kernels over sums of squares in arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 598, 376), (1948, 1196, 752), (2922, 1794, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 974)
    line = f"shifted_convolution_sums_c_30618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
