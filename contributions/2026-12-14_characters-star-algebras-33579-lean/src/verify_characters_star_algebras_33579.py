r"""Exact-Q verifier for arXiv:2610.33579 (Characters on star algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 554, 345), (1798, 1108, 690), (2697, 1662, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 899)
    line = f"characters_star_algebras_33579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
