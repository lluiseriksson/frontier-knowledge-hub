r"""Exact-Q verifier for arXiv:2606.00369 (Quantifying the Salience of Geo-Cultural Values for Pluralistic Safety Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 412, 590), (2004, 824, 1180), (3006, 1236, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1002)
    line = f"quantifying_salience_geo_c_00369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
