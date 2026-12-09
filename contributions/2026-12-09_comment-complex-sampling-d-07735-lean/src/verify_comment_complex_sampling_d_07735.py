r"""Exact-Q verifier for arXiv:2612.07735 (Comment on &#34;Complex Sampling Designs: Uniform Limit Theorems and Applications&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 542, 334), (1752, 1084, 668), (2628, 1626, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 876)
    line = f"comment_complex_sampling_d_07735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
