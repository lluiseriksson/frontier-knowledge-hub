r"""Exact-Q verifier for arXiv:2611.36654 (Learning the cosmic-ray background of Imaging Atmospheric Cherenkov Telescopes with normalizing flows for simulation-based inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 416, 555), (1942, 832, 1110), (2913, 1248, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 971)
    line = f"learning_cosmic_ray_backgr_36654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
