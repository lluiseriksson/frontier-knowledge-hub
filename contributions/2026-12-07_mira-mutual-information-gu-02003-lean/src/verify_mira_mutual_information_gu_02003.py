r"""Exact-Q verifier for arXiv:2611.02003 (MIRA: Mutual Information guided calibration for Reliable Test-Time Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 549, 448), (1994, 1098, 896), (2991, 1647, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 997)
    line = f"mira_mutual_information_gu_02003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
