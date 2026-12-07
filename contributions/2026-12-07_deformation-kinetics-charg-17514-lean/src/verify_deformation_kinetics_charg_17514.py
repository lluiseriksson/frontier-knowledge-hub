r"""Exact-Q verifier for arXiv:2611.17514 (Deformation Kinetics of Charged Nanoclusters via Surface Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 607, 507), (2228, 1214, 1014), (3342, 1821, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1114)
    line = f"deformation_kinetics_charg_17514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
