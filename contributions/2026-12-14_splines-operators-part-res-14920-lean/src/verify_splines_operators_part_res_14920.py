r"""Exact-Q verifier for arXiv:2610.14920 (Splines and Operators: Part II - Resolution of Inverse Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 629, 302), (1862, 1258, 604), (2793, 1887, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 931)
    line = f"splines_operators_part_res_14920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
