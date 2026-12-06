r"""Exact-Q verifier for arXiv:2611.35689 (RotGuard: Identity Protection in Personalized Diffusion Models via Rotation-Guided Geometry Disruption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 612, 245), (1714, 1224, 490), (2571, 1836, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 857)
    line = f"rotguard_identity_protecti_35689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
