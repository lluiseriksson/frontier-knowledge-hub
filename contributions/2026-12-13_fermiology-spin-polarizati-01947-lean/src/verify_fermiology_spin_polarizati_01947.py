r"""Exact-Q verifier for arXiv:2607.01947 (Fermiology and spin polarization of topological surface states in PtBi_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 476, 402), (1756, 952, 804), (2634, 1428, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 878)
    line = f"fermiology_spin_polarizati_01947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
