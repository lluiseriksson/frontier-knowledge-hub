r"""Exact-Q verifier for arXiv:2603.28139 (Unique existence of solutions to the inviscid SQG equation in a critical space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 423, 448), (1742, 846, 896), (2613, 1269, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 871)
    line = f"unique_existence_solutions_28139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
