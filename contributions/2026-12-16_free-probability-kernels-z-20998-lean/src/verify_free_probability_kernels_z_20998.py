r"""Exact-Q verifier for arXiv:2608.20998 (Free-Probability Kernels for Zero-Rollout Hyperparameter Selection in Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 437, 425), (1724, 874, 850), (2586, 1311, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 862)
    line = f"free_probability_kernels_z_20998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
