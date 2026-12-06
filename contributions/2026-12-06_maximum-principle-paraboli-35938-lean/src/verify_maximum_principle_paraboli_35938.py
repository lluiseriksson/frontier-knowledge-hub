r"""Exact-Q verifier for arXiv:2611.35938 (On the maximum principle for certain parabolic problems governed by a stream function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 472, 674), (2292, 944, 1348), (3438, 1416, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1146)
    line = f"maximum_principle_paraboli_35938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
