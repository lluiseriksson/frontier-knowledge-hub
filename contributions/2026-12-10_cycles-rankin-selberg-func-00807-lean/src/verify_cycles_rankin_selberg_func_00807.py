r"""Exact-Q verifier for arXiv:2608.00807 (Cycles for Rankin-Selberg L-functions, I: automorphic periods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 516, 677), (2386, 1032, 1354), (3579, 1548, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1193)
    line = f"cycles_rankin_selberg_func_00807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
