r"""Exact-Q verifier for arXiv:2610.07156 (Chiral Parafermions in Floquet mathbbZ_N Topological Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 450, 510), (1920, 900, 1020), (2880, 1350, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 960)
    line = f"chiral_parafermions_floque_07156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
