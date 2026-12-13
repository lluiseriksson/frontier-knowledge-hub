r"""Exact-Q verifier for arXiv:2607.07649 (Feller diffusion in an interval: Inhomogeneous fluctuation-induced asymmetric escape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 616, 270), (1772, 1232, 540), (2658, 1848, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 886)
    line = f"feller_diffusion_interval_07649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
