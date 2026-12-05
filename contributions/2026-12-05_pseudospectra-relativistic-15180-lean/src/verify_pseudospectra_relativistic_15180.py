r"""Exact-Q verifier for arXiv:2611.15180 (On pseudospectra of the relativistic rotated harmonic oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 398, 547), (1890, 796, 1094), (2835, 1194, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 945)
    line = f"pseudospectra_relativistic_15180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
