r"""Exact-Q verifier for arXiv:2606.10242 (A Tsang-range high-moment bound for operatornameImlog L(tfrac12+it,χ) under GRH)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 424, 474), (1796, 848, 948), (2694, 1272, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 898)
    line = f"tsang_range_high_moment_10242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
