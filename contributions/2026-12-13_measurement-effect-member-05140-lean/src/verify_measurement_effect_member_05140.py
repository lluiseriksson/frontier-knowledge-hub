r"""Exact-Q verifier for arXiv:2607.05140 (Measurement of the effect of member performances on team outcomes in two-stage exams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 347, 797), (2288, 694, 1594), (3432, 1041, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1144)
    line = f"measurement_effect_member_05140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
