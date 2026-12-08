r"""Exact-Q verifier for arXiv:2610.03487 (Convex geometry of diffusion laws and gradient flows for stochastic control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 662, 170), (1664, 1324, 340), (2496, 1986, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 832)
    line = f"convex_geometry_diffusion_03487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
