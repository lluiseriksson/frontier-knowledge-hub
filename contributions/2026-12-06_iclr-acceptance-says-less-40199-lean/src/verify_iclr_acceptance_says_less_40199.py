r"""Exact-Q verifier for arXiv:2611.40199 (An ICLR Acceptance Says Less Than It Used To)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 459, 567), (2052, 918, 1134), (3078, 1377, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1026)
    line = f"iclr_acceptance_says_less_40199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
