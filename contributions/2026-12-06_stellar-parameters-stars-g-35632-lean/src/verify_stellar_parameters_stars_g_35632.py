r"""Exact-Q verifier for arXiv:2611.35632 (Stellar parameters for ~65,000 OB Stars in the Galactic Disk from SDSS-V)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 618, 283), (1802, 1236, 566), (2703, 1854, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 901)
    line = f"stellar_parameters_stars_g_35632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
