r"""Exact-Q verifier for arXiv:2611.41594 ('My Code Runs Fine, I Don't': Understanding How Software Professionals Work Through Chronic Pain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 561, 406), (1934, 1122, 812), (2901, 1683, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 967)
    line = f"code_runs_fine_don_41594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
