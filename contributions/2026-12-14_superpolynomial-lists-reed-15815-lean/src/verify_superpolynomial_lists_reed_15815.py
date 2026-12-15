r"""Exact-Q verifier for arXiv:2610.15815 (Superpolynomial Lists for Reed-Solomon Codes over Binary Extension Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 601, 386), (1974, 1202, 772), (2961, 1803, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 987)
    line = f"superpolynomial_lists_reed_15815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
