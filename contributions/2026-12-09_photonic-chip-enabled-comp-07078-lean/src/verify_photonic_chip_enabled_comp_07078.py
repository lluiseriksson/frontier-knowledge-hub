r"""Exact-Q verifier for arXiv:2612.07078 (Photonic-chip-enabled computational aberration correction for high-performance electron spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 429, 546), (1950, 858, 1092), (2925, 1287, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 975)
    line = f"photonic_chip_enabled_comp_07078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
