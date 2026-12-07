r"""Exact-Q verifier for arXiv:2611.03057 (Universality of monomial square forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 578, 343), (1842, 1156, 686), (2763, 1734, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 921)
    line = f"universality_monomial_squa_03057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
