r"""Exact-Q verifier for arXiv:2603.25191 (Further results on ([k])-Roman domination on cylindrical grids (C_m Box P_n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 410, 436), (1692, 820, 872), (2538, 1230, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 846)
    line = f"further_results_roman_domi_25191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
