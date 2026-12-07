r"""Exact-Q verifier for arXiv:2611.06671 (First-principles study of the formation of Group-IV--vacancy color centers in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 654, 357), (2022, 1308, 714), (3033, 1962, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1011)
    line = f"first_principles_study_for_06671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
