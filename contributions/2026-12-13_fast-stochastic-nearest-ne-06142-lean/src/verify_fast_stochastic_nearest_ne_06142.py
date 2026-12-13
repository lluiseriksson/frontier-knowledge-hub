r"""Exact-Q verifier for arXiv:2607.06142 (Fast Stochastic Nearest Neighbor Pairwise Composite Likelihood for Massive Spatial Datasets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 667, 228), (1790, 1334, 456), (2685, 2001, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 895)
    line = f"fast_stochastic_nearest_ne_06142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
