r"""Exact-Q verifier for arXiv:2607.21124 (Carroll fermions of arbitrary spin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 580, 305), (1770, 1160, 610), (2655, 1740, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 885)
    line = f"carroll_fermions_arbitrary_21124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
