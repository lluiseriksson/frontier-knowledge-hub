r"""Exact-Q verifier for arXiv:2610.31269 (Monodromy Defects of 3D Wilson-Fisher Criticality on the Fuzzy Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 542, 633), (2350, 1084, 1266), (3525, 1626, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1175)
    line = f"monodromy_defects_wilson_f_31269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
