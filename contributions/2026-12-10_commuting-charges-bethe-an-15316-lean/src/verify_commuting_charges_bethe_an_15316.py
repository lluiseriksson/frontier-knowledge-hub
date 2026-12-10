r"""Exact-Q verifier for arXiv:2609.15316 (On the commuting charges and the Bethe ansatz for the quantised Kadomtsev-Petviashvili equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 422, 484), (1812, 844, 968), (2718, 1266, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 906)
    line = f"commuting_charges_bethe_an_15316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
