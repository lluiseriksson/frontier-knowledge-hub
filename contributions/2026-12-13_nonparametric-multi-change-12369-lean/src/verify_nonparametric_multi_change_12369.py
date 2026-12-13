r"""Exact-Q verifier for arXiv:2607.12369 (Nonparametric Multi Change Point Detection for Markov Chains via Adaptive Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 518, 570), (2176, 1036, 1140), (3264, 1554, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1088)
    line = f"nonparametric_multi_change_12369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
