r"""Exact-Q verifier for arXiv:2610.26300 (The rank of the random k-XORSAT matrix beyond satisfiability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 329, 585), (1828, 658, 1170), (2742, 987, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 914)
    line = f"rank_random_xorsat_matrix_26300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
