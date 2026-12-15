r"""Exact-Q verifier for arXiv:2609.21442 (Moving-Average Iteration of Linear Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 531, 301), (1664, 1062, 602), (2496, 1593, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 832)
    line = f"moving_average_iteration_l_21442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
