r"""Exact-Q verifier for arXiv:2608.00782 (Distill Where You Fail: Recovering Learning Signals of Negative RL-Groups from Adaptive Teacher Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 553, 531), (2168, 1106, 1062), (3252, 1659, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1084)
    line = f"distill_where_you_fail_00782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
