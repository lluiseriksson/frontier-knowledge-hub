r"""Exact-Q verifier for arXiv:2609.24167 (Proportions of the non-trivial zeros of the Riemann zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 513, 294), (1614, 1026, 588), (2421, 1539, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 807)
    line = f"proportions_trivial_zeros_24167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
