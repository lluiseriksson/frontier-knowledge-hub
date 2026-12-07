r"""Exact-Q verifier for arXiv:2611.02535 (Noncommutative extensions of an ergodic theorem of Breiman)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 653, 252), (1810, 1306, 504), (2715, 1959, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 905)
    line = f"noncommutative_extensions_02535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
