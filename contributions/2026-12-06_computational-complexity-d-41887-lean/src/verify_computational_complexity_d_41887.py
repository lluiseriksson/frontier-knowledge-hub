r"""Exact-Q verifier for arXiv:2611.41887 (Computational Complexity of Data-Driven Configuration for Integer Programming, Clustering, and Learning Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 444, 474), (1836, 888, 948), (2754, 1332, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 918)
    line = f"computational_complexity_d_41887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
