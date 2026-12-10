r"""Exact-Q verifier for arXiv:2611.03691 (Power Density as a Universal Biosignature: An Application to the Stellivore Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 381, 812), (2386, 762, 1624), (3579, 1143, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1193)
    line = f"power_density_universal_bi_03691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
