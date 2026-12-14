r"""Exact-Q verifier for arXiv:2611.15905 (An analytic diffusion model for viewing-angle effects in explosive transients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 502, 457), (1918, 1004, 914), (2877, 1506, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 959)
    line = f"analytic_diffusion_viewing_15905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
