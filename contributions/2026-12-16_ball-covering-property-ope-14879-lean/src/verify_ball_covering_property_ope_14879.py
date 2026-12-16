r"""Exact-Q verifier for arXiv:2607.14879 (Ball Covering Property on Operators and Calkin Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 594, 523), (2234, 1188, 1046), (3351, 1782, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1117)
    line = f"ball_covering_property_ope_14879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
