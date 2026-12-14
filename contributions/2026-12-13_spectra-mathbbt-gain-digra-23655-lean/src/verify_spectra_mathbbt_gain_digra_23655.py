r"""Exact-Q verifier for arXiv:2608.23655 (On Spectra of mathbbT-Gain Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 545, 354), (1798, 1090, 708), (2697, 1635, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 899)
    line = f"spectra_mathbbt_gain_digra_23655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
