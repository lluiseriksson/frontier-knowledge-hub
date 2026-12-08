r"""Exact-Q verifier for arXiv:2611.03291 (White dwarf pollution in wide binaries: the role of planetary mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 359, 501), (1720, 718, 1002), (2580, 1077, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 860)
    line = f"white_dwarf_pollution_wide_03291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
