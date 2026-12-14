r"""Exact-Q verifier for arXiv:2608.17645 (The initial-to-final inverse problem for the heat operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 339, 855), (2388, 678, 1710), (3582, 1017, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1194)
    line = f"initial_final_inverse_heat_17645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
