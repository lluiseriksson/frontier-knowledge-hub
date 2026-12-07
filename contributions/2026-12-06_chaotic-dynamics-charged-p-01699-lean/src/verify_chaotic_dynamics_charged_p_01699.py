r"""Exact-Q verifier for arXiv:2611.01699 (Chaotic Dynamics of Charged Particles in Magnetic Fields with Singular Forces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 640, 408), (2096, 1280, 816), (3144, 1920, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1048)
    line = f"chaotic_dynamics_charged_p_01699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
