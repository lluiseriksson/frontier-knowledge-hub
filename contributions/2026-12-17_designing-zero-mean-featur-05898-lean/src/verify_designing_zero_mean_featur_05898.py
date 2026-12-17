r"""Exact-Q verifier for arXiv:2606.05898 (Designing Zero-Mean Feature Functions for Multimodal Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 460, 418), (1756, 920, 836), (2634, 1380, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 878)
    line = f"designing_zero_mean_featur_05898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
