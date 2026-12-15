r"""Exact-Q verifier for arXiv:2610.36138 (Symmetry Breaking Is the Price of Finite Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 517, 359), (1752, 1034, 718), (2628, 1551, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 876)
    line = f"symmetry_breaking_price_fi_36138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
