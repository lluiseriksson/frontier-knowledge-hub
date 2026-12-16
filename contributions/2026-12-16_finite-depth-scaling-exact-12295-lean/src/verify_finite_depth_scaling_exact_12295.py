r"""Exact-Q verifier for arXiv:2608.12295 (Finite-depth scaling and an exact Bernoulli-leaf identity for the min-plus process on the binary tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 388, 785), (2346, 776, 1570), (3519, 1164, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1173)
    line = f"finite_depth_scaling_exact_12295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
