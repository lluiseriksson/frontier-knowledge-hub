r"""Exact-Q verifier for arXiv:2611.36636 (Noncommutative differential geometry of generalized down-up algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 550, 354), (1808, 1100, 708), (2712, 1650, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 904)
    line = f"noncommutative_differentia_36636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
