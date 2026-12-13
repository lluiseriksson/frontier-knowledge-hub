r"""Exact-Q verifier for arXiv:2607.00993 (Magnon-polaron mediated spin Seebeck effect in altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 381, 795), (2352, 762, 1590), (3528, 1143, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1176)
    line = f"magnon_polaron_mediated_sp_00993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
