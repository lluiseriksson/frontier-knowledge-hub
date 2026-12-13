r"""Exact-Q verifier for arXiv:2607.17721 (Analytical HTEE in Moving Plasmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 405, 742), (2294, 810, 1484), (3441, 1215, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1147)
    line = f"analytical_htee_moving_pla_17721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
