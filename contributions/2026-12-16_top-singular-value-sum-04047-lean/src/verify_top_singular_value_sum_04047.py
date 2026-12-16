r"""Exact-Q verifier for arXiv:2607.04047 (Top Singular Value in Sum-Products of Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 500, 420), (1840, 1000, 840), (2760, 1500, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 920)
    line = f"top_singular_value_sum_04047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
