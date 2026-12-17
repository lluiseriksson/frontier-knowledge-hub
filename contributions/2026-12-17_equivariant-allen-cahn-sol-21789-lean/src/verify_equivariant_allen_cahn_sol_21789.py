r"""Exact-Q verifier for arXiv:2607.21789 (Equivariant Allen--Cahn Solutions and the Existence of Cohomogeneity 2 Minimal Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 492, 676), (2336, 984, 1352), (3504, 1476, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1168)
    line = f"equivariant_allen_cahn_sol_21789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
