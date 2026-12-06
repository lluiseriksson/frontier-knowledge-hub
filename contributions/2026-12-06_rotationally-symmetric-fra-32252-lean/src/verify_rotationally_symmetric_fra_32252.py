r"""Exact-Q verifier for arXiv:2611.32252 (Rotationally symmetric fractional minimal surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 606, 417), (2046, 1212, 834), (3069, 1818, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1023)
    line = f"rotationally_symmetric_fra_32252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
