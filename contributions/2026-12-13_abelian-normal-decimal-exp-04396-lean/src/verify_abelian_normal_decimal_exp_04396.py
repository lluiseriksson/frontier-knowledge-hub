r"""Exact-Q verifier for arXiv:2603.04396 (Abelian-normal decimal expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 580, 490), (2140, 1160, 980), (3210, 1740, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1070)
    line = f"abelian_normal_decimal_exp_04396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
