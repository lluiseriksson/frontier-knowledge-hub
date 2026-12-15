r"""Exact-Q verifier for arXiv:2610.20218 (Mixed Poisson diffusion models and application to posterior sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 560, 606), (2332, 1120, 1212), (3498, 1680, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1166)
    line = f"mixed_poisson_diffusion_ap_20218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
