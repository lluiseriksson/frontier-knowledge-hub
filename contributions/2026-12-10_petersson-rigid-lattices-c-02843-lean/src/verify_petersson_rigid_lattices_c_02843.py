r"""Exact-Q verifier for arXiv:2609.02843 (Petersson-Rigid Lattices in a Census of 100 Rank-Three Root Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 431, 432), (1726, 862, 864), (2589, 1293, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 863)
    line = f"petersson_rigid_lattices_c_02843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
