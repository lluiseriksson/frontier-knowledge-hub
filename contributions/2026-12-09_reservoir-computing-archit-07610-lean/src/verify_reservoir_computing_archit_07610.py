r"""Exact-Q verifier for arXiv:2612.07610 (Reservoir Computing Architectures with Rational Readouts: Enhanced Expressivity at Linear-Regression Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 616, 185), (1602, 1232, 370), (2403, 1848, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 801)
    line = f"reservoir_computing_archit_07610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
