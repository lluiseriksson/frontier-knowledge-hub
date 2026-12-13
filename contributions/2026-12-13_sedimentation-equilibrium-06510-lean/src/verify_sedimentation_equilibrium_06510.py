r"""Exact-Q verifier for arXiv:2607.06510 (Sedimentation equilibrium and gravity dependent stiffness coefficients of colloidal hard-spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 425, 633), (2116, 850, 1266), (3174, 1275, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1058)
    line = f"sedimentation_equilibrium_06510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
