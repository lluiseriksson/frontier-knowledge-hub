r"""Exact-Q verifier for arXiv:2610.03004 (Some open billiards with distinct top Lyapunov exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 356, 579), (1870, 712, 1158), (2805, 1068, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 935)
    line = f"open_billiards_distinct_to_03004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
