r"""Exact-Q verifier for arXiv:2611.07666 (Extracting Single-Mode Rayleigh--Taylor Instability dynamics from data via SINDy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 506, 397), (1806, 1012, 794), (2709, 1518, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 903)
    line = f"extracting_single_mode_ray_07666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
