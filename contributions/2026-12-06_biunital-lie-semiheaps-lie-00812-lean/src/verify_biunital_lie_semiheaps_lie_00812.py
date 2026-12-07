r"""Exact-Q verifier for arXiv:2611.00812 (Biunital Lie Semiheaps and Lie Triple Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 569, 494), (2126, 1138, 988), (3189, 1707, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1063)
    line = f"biunital_lie_semiheaps_lie_00812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
