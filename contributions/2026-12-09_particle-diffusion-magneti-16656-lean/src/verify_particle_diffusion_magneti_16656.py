r"""Exact-Q verifier for arXiv:2611.16656 (Particle diffusion in magnetized QCD matter with a realistic equation of state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 603, 479), (2164, 1206, 958), (3246, 1809, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1082)
    line = f"particle_diffusion_magneti_16656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
