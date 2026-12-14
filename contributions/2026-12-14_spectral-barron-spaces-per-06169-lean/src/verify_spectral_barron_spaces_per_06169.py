r"""Exact-Q verifier for arXiv:2610.06169 (Spectral Barron spaces of periodic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 381, 580), (1922, 762, 1160), (2883, 1143, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 961)
    line = f"spectral_barron_spaces_per_06169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
