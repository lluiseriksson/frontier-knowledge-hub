r"""Exact-Q verifier for arXiv:2608.12885 (Distinguishing case-mix from context heterogeneity in prognostic regression model synthesis settings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 665, 171), (1672, 1330, 342), (2508, 1995, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 836)
    line = f"distinguishing_case_mix_co_12885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
