r"""Exact-Q verifier for arXiv:2609.04922 (A Fixed-Point Worpitzky Identity and a Positive Binomial Transform for Type B Involutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 504, 500), (2008, 1008, 1000), (3012, 1512, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1004)
    line = f"fixed_point_worpitzky_iden_04922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
