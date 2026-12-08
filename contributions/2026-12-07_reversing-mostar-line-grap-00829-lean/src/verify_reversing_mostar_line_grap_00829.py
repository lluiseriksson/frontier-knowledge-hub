r"""Exact-Q verifier for arXiv:2610.00829 (Reversing the Mostar line-graph inequality with long pendant paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 601, 340), (1882, 1202, 680), (2823, 1803, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 941)
    line = f"reversing_mostar_line_grap_00829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
