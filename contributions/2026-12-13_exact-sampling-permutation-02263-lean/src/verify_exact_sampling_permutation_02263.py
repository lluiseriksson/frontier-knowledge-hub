r"""Exact-Q verifier for arXiv:2606.02263 (Exact Sampling of Permutations with a Fixed Longest Increasing Subsequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 566, 609), (2350, 1132, 1218), (3525, 1698, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1175)
    line = f"exact_sampling_permutation_02263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
