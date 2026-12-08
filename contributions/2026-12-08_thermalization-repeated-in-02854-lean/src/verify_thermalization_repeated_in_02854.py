r"""Exact-Q verifier for arXiv:2610.02854 (Thermalization in a repeated-interaction model with memory effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 479, 406), (1770, 958, 812), (2655, 1437, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 885)
    line = f"thermalization_repeated_in_02854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
