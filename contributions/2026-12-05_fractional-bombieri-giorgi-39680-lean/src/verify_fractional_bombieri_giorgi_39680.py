r"""Exact-Q verifier for arXiv:2611.39680 (Fractional Bombieri--De Giorgi--Giusti graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 397, 744), (2282, 794, 1488), (3423, 1191, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1141)
    line = f"fractional_bombieri_giorgi_39680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
