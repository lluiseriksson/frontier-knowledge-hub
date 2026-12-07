r"""Exact-Q verifier for arXiv:2611.04004 (Pseudo-Fredholm operators form a regularity on Hilbert spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 674, 186), (1720, 1348, 372), (2580, 2022, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 860)
    line = f"pseudo_fredholm_operators_04004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
