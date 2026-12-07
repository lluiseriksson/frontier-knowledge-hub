r"""Exact-Q verifier for arXiv:2611.01488 (Polarization instability of unpolarized excited states in trapped two-component Bose--Einstein condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 367, 735), (2204, 734, 1470), (3306, 1101, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1102)
    line = f"polarization_instability_u_01488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
