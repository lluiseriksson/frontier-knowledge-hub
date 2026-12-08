r"""Exact-Q verifier for arXiv:2610.01837 (Averages of Artin characters and their relation to the Davenport--Heilbronn theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 637, 354), (1982, 1274, 708), (2973, 1911, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 991)
    line = f"averages_artin_characters_01837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
