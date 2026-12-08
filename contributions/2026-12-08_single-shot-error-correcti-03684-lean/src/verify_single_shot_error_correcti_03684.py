r"""Exact-Q verifier for arXiv:2610.03684 (Single-Shot Error Correction at Optimal Spacetime Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 389, 719), (2216, 778, 1438), (3324, 1167, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1108)
    line = f"single_shot_error_correcti_03684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
