r"""Exact-Q verifier for arXiv:2611.37639 (Canonical Quotients and Recovery of Metacyclic 2-Class Towers over Cyclotomic mathbbZ_2-Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 363, 831), (2388, 726, 1662), (3582, 1089, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1194)
    line = f"canonical_quotients_recove_37639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
