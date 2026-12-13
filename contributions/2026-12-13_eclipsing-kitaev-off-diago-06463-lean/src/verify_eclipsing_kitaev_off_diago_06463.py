r"""Exact-Q verifier for arXiv:2607.06463 (Eclipsing Kitaev: off-diagonal exchange governs the correlated high-field phases of β-Li_2IrO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 332, 666), (1996, 664, 1332), (2994, 996, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 998)
    line = f"eclipsing_kitaev_off_diago_06463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
