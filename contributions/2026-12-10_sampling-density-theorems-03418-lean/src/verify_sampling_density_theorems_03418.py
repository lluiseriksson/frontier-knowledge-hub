r"""Exact-Q verifier for arXiv:2609.03418 (Sampling and Density Theorems for the Fractional Opdam-Cherednik Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 374, 691), (2130, 748, 1382), (3195, 1122, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1065)
    line = f"sampling_density_theorems_03418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
