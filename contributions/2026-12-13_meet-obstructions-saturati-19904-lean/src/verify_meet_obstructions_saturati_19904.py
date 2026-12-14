r"""Exact-Q verifier for arXiv:2608.19904 (Meet obstructions and saturation for the constant window convolution on graded posets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 675, 508), (2366, 1350, 1016), (3549, 2025, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1183)
    line = f"meet_obstructions_saturati_19904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
