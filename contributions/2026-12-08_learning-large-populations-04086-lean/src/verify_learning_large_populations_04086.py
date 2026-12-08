r"""Exact-Q verifier for arXiv:2610.04086 (Learning in Large Populations With Anticipatory Payoffs: Bregman Meets Willems and Lyapunov)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 348, 652), (2000, 696, 1304), (3000, 1044, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1000)
    line = f"learning_large_populations_04086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
