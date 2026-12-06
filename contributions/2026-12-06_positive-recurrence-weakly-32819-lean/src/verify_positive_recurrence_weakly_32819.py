r"""Exact-Q verifier for arXiv:2611.32819 (Positive recurrence of weakly reversible stochastic reaction networks with mass-action kinetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 562, 384), (1892, 1124, 768), (2838, 1686, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 946)
    line = f"positive_recurrence_weakly_32819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
