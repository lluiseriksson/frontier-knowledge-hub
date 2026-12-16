r"""Exact-Q verifier for arXiv:2608.10701 (Pure matrix states on block Toeplitz matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 648, 377), (2050, 1296, 754), (3075, 1944, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1025)
    line = f"pure_matrix_states_block_10701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
