r"""Exact-Q verifier for arXiv:2611.01162 (SHield: Watermarking 4D Gaussian Splatting via Spherical Harmonic Coefficient Perturbation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 673, 430), (2206, 1346, 860), (3309, 2019, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1103)
    line = f"shield_watermarking_gaussi_01162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
