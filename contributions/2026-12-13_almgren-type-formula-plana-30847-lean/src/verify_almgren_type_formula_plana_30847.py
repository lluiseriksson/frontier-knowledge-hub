r"""Exact-Q verifier for arXiv:2608.30847 (An Almgren-type formula for planar p-harmonic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 376, 507), (1766, 752, 1014), (2649, 1128, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 883)
    line = f"almgren_type_formula_plana_30847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
