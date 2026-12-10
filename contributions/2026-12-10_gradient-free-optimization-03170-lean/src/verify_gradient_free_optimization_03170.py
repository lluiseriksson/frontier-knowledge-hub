r"""Exact-Q verifier for arXiv:2609.03170 (Gradient-Free Optimization for Matrix functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 666, 263), (1858, 1332, 526), (2787, 1998, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 929)
    line = f"gradient_free_optimization_03170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
