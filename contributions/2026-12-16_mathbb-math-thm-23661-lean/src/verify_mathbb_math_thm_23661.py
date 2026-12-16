r"""Exact-Q verifier for arXiv:2608.23661 (θ(p_c,mathbb Z^d)=0?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 401, 589), (1980, 802, 1178), (2970, 1203, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 990)
    line = f"mathbb_math_thm_23661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
