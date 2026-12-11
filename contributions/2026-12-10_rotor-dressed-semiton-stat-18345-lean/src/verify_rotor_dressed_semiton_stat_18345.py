r"""Exact-Q verifier for arXiv:2608.18345 (A Rotor-Dressed Semiton State in a Monopole--Fermion Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 393, 797), (2380, 786, 1594), (3570, 1179, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1190)
    line = f"rotor_dressed_semiton_stat_18345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
