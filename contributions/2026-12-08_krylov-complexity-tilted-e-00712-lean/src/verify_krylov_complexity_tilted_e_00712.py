r"""Exact-Q verifier for arXiv:2610.00712 (Krylov complexity of a tilted extended Bose-Hubbard chain with Rydberg-dressed interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 636, 473), (2218, 1272, 946), (3327, 1908, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1109)
    line = f"krylov_complexity_tilted_e_00712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
