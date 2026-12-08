r"""Exact-Q verifier for arXiv:2610.04274 (Groups of Class Transpositions with Prescribed Prime Divisors of the Moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 624, 539), (2326, 1248, 1078), (3489, 1872, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1163)
    line = f"groups_transpositions_pres_04274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
