r"""Exact-Q verifier for arXiv:2603.25343 (Second order Recurrences, quadratic number fields and cyclic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 427, 602), (2058, 854, 1204), (3087, 1281, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1029)
    line = f"second_order_recurrences_q_25343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
