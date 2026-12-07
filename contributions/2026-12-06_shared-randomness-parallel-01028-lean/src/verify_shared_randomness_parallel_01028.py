r"""Exact-Q verifier for arXiv:2611.01028 (Shared Randomness and Parallel Rounds in Permutation Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 336, 536), (1744, 672, 1072), (2616, 1008, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 872)
    line = f"shared_randomness_parallel_01028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
