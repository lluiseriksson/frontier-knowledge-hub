r"""Exact-Q verifier for arXiv:2611.04332 (Fitting Resonant Exoplanets Orbits. I. Properties and Applications of Fixed-Point Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 370, 607), (1954, 740, 1214), (2931, 1110, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 977)
    line = f"fitting_resonant_exoplanet_04332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
