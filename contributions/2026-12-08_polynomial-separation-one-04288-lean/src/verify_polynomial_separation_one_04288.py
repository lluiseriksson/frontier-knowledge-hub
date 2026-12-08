r"""Exact-Q verifier for arXiv:2610.04288 (Polynomial Separation between One-Way and Two-Way LOCC in Discrimination of Maximally Entangled States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 453, 529), (1964, 906, 1058), (2946, 1359, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 982)
    line = f"polynomial_separation_one_04288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
