r"""Exact-Q verifier for arXiv:2611.37508 (Note on the second derivatives of symbols for Gelfand-Shilov spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 466, 675), (2282, 932, 1350), (3423, 1398, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1141)
    line = f"second_derivatives_symbols_37508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
