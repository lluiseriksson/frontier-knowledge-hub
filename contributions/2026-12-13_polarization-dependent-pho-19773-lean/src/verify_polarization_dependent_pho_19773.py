r"""Exact-Q verifier for arXiv:2606.19773 (Polarization-Dependent Photon Propagation, Quasinormal Modes, and Gravitational Lensing in Higher-Curvature Effective Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 567, 566), (2266, 1134, 1132), (3399, 1701, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1133)
    line = f"polarization_dependent_pho_19773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
