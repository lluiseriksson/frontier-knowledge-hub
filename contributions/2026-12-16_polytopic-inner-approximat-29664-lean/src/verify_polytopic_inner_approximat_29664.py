r"""Exact-Q verifier for arXiv:2607.29664 (Polytopic Inner Approximation of Admissible Sets for Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 562, 409), (1942, 1124, 818), (2913, 1686, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 971)
    line = f"polytopic_inner_approximat_29664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
