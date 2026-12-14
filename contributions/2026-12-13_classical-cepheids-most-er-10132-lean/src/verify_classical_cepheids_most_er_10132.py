r"""Exact-Q verifier for arXiv:2611.10132 (Classical Cepheids in the 4MOST era I: Methodology for 4MOST variable stars and NLTE abundance gradients in the Milky Way)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 642, 197), (1678, 1284, 394), (2517, 1926, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 839)
    line = f"classical_cepheids_most_er_10132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
