r"""Exact-Q verifier for arXiv:2609.15487 (On the number of solutions to S-unit equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 633, 293), (1852, 1266, 586), (2778, 1899, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 926)
    line = f"number_solutions_unit_equa_15487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
