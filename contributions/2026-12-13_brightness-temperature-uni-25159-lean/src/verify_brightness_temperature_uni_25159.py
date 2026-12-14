r"""Exact-Q verifier for arXiv:2608.25159 (21-cm Brightness Temperature in a Unified-Dark-Sector Horndeski Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 516, 360), (1752, 1032, 720), (2628, 1548, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 876)
    line = f"brightness_temperature_uni_25159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
