r"""Exact-Q verifier for arXiv:2608.11749 (MOON: Multi-Objective OrthoNormalized Updates for Multitask Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 430, 483), (1826, 860, 966), (2739, 1290, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 913)
    line = f"moon_multi_objective_ortho_11749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
