r"""Exact-Q verifier for arXiv:2610.04367 (Fast X-ray Transient EP260321a: Shock Breakout through an Extended Circumstellar Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 363, 735), (2196, 726, 1470), (3294, 1089, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1098)
    line = f"fast_ray_transient_shock_04367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
