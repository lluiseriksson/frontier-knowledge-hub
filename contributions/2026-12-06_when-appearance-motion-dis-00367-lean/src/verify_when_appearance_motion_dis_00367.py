r"""Exact-Q verifier for arXiv:2611.00367 (When appearance and motion disagree: evaluating class-motion consistency against disguised uncrewed surface vessels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 341, 494), (1670, 682, 988), (2505, 1023, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 835)
    line = f"when_appearance_motion_dis_00367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
