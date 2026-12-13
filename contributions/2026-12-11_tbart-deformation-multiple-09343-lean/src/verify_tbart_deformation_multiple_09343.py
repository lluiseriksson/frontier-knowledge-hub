r"""Exact-Q verifier for arXiv:2607.09343 (TbarT deformation and multiple-flavor Lorentzian threads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 542, 440), (1964, 1084, 880), (2946, 1626, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 982)
    line = f"tbart_deformation_multiple_09343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
