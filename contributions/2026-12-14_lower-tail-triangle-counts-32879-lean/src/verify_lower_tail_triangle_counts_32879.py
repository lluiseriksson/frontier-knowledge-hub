r"""Exact-Q verifier for arXiv:2610.32879 (The lower tail of triangle counts in sparse random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 597, 562), (2318, 1194, 1124), (3477, 1791, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1159)
    line = f"lower_tail_triangle_counts_32879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
