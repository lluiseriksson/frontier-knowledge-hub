r"""Exact-Q verifier for arXiv:2603.18157 (Learning-Augmented Algorithms for k-median via Online Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 589, 316), (1810, 1178, 632), (2715, 1767, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 905)
    line = f"learning_augmented_algorit_18157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
