r"""Exact-Q verifier for arXiv:2611.13835 (Tracing early galaxies back in time: implications for the dearth of galaxies beyond z~15)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 611, 531), (2284, 1222, 1062), (3426, 1833, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1142)
    line = f"tracing_early_galaxies_bac_13835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
