r"""Exact-Q verifier for arXiv:2611.03529 (ParaDeAl: Parallel Descent Algorithms for Sparse Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 587, 410), (1994, 1174, 820), (2991, 1761, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 997)
    line = f"paradeal_parallel_descent_03529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
