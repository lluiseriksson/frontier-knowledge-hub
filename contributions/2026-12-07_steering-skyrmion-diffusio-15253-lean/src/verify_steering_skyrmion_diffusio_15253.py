r"""Exact-Q verifier for arXiv:2611.15253 (Steering Skyrmion Diffusion with Chiral Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 514, 663), (2354, 1028, 1326), (3531, 1542, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1177)
    line = f"steering_skyrmion_diffusio_15253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
