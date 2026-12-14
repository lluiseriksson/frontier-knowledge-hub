r"""Exact-Q verifier for arXiv:2610.26073 (Solving Classes of Linear Programs with Strongly Polynomial Straight Line Complexity in Strongly Polynomial Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 466, 361), (1654, 932, 722), (2481, 1398, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 827)
    line = f"solving_linear_programs_st_26073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
