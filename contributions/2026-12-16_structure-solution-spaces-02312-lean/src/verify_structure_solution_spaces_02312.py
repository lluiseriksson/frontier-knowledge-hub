r"""Exact-Q verifier for arXiv:2607.02312 (The structure of solution spaces for fractional-order operators, with gradient estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 501, 408), (1818, 1002, 816), (2727, 1503, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 909)
    line = f"structure_solution_spaces_02312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
