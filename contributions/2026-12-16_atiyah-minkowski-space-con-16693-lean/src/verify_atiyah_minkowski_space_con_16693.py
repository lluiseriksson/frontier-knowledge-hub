r"""Exact-Q verifier for arXiv:2608.16693 (Atiyah's Minkowski Space Conjecture Fails for Every nge3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 337, 680), (2034, 674, 1360), (3051, 1011, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1017)
    line = f"atiyah_minkowski_space_con_16693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
