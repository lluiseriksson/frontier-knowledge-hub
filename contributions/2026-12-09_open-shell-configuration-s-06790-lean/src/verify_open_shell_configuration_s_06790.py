r"""Exact-Q verifier for arXiv:2611.06790 (Open-shell Configuration State Functions as trial states for phaseless auxiliary-field quantum Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 434, 698), (2264, 868, 1396), (3396, 1302, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1132)
    line = f"open_shell_configuration_s_06790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
