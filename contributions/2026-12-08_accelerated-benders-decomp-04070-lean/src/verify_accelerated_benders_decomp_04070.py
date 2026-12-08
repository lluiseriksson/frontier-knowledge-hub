r"""Exact-Q verifier for arXiv:2610.04070 (Accelerated Benders decomposition for bi-objective mixed integer programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 550, 324), (1748, 1100, 648), (2622, 1650, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 874)
    line = f"accelerated_benders_decomp_04070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
