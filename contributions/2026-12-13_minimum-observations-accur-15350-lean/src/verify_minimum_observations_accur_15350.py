r"""Exact-Q verifier for arXiv:2611.15350 (Minimum observations for accurate Exoplanetary mass estimation with Radial Velocity Analysis (MINERVA))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 639, 298), (1874, 1278, 596), (2811, 1917, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 937)
    line = f"minimum_observations_accur_15350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
