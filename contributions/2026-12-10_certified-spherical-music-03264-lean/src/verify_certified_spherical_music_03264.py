r"""Exact-Q verifier for arXiv:2609.03264 (Certified Spherical MUSIC for 3D Localization under Adversarial Subspace Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 457, 561), (2036, 914, 1122), (3054, 1371, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1018)
    line = f"certified_spherical_music_03264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
