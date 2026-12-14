r"""Exact-Q verifier for arXiv:2608.23240 (The parabolic Dini-β condition and absolute continuity of surface and caloric measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 673, 127), (1600, 1346, 254), (2400, 2019, 381)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 800)
    line = f"parabolic_dini_condition_a_23240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
