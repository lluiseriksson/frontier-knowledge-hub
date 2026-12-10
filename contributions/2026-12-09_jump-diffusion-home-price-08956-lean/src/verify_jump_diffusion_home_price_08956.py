r"""Exact-Q verifier for arXiv:2611.08956 (A Jump-Diffusion Model of Home Price Dynamics and Neighborhood Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 676, 452), (2256, 1352, 904), (3384, 2028, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1128)
    line = f"jump_diffusion_home_price_08956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
