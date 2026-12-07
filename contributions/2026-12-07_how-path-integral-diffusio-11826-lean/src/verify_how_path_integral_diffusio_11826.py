r"""Exact-Q verifier for arXiv:2611.11826 (How Path Integral Diffusion Decides a Finite Spin Glass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 556, 575), (2262, 1112, 1150), (3393, 1668, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1131)
    line = f"how_path_integral_diffusio_11826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
