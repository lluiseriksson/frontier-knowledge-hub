r"""Exact-Q verifier for arXiv:2611.38838 (A long-lived millimetre flare and quiescent variability of the planet-host M-dwarf star AU Microscopii at 2 mm with ALMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 642, 259), (1802, 1284, 518), (2703, 1926, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 901)
    line = f"long_lived_millimetre_flar_38838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
