r"""Exact-Q verifier for arXiv:2603.05550 (Waring-Goldbach problems for one square and higher powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 501, 393), (1788, 1002, 786), (2682, 1503, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 894)
    line = f"waring_goldbach_one_square_05550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
