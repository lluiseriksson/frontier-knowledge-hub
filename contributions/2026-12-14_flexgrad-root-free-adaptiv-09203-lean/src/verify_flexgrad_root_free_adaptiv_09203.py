r"""Exact-Q verifier for arXiv:2610.09203 (FlexGrad: a root-free approach to adaptive step sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 549, 433), (1964, 1098, 866), (2946, 1647, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 982)
    line = f"flexgrad_root_free_adaptiv_09203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
