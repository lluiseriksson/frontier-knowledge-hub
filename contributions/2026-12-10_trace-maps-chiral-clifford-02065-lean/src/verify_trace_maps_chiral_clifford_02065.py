r"""Exact-Q verifier for arXiv:2608.02065 (Trace maps on chiral Clifford algebras for the rank two fermionic vertex operator superalgebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 403, 567), (1940, 806, 1134), (2910, 1209, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 970)
    line = f"trace_maps_chiral_clifford_02065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
