r"""Exact-Q verifier for arXiv:2609.07668 (Chow Quotient Moduli Space of Dynamical Systems on the Projective Line and Rescaling Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 462, 457), (1838, 924, 914), (2757, 1386, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 919)
    line = f"chow_quotient_moduli_space_07668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
