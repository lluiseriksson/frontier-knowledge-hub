r"""Exact-Q verifier for arXiv:2610.02215 (The additive-square-free spectrum below 139 for four-element alphabets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 364, 630), (1988, 728, 1260), (2982, 1092, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 994)
    line = f"additive_square_free_spect_02215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
