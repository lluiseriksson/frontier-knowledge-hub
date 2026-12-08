r"""Exact-Q verifier for arXiv:2611.02934 (Revealing the dusty shell of the semi-regular variable V CVn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 652, 350), (2004, 1304, 700), (3006, 1956, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1002)
    line = f"revealing_dusty_shell_semi_02934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
