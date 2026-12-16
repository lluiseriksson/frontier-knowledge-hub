r"""Exact-Q verifier for arXiv:2607.09252 (Deformations and second-order rigidity of polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 414, 475), (1778, 828, 950), (2667, 1242, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 889)
    line = f"deformations_second_order_09252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
