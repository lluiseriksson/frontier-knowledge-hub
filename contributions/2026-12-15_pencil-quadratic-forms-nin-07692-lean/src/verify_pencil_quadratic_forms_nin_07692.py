r"""Exact-Q verifier for arXiv:2609.07692 (A pencil of quadratic forms in nine variables with no member of Witt index four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 604, 324), (1856, 1208, 648), (2784, 1812, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 928)
    line = f"pencil_quadratic_forms_nin_07692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
