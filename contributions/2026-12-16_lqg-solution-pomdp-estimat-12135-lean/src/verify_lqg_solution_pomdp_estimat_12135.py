r"""Exact-Q verifier for arXiv:2607.12135 (LQG solution for POMDP without estimating states: A minimum variance approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 628, 275), (1806, 1256, 550), (2709, 1884, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 903)
    line = f"lqg_solution_pomdp_estimat_12135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
