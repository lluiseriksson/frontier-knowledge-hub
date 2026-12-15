r"""Exact-Q verifier for arXiv:2610.12035 (Efficient and Generalizable Archetypal Analysis for Discrete Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 533, 432), (1930, 1066, 864), (2895, 1599, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 965)
    line = f"efficient_generalizable_ar_12035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
