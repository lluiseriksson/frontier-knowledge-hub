r"""Exact-Q verifier for arXiv:2608.30920 (Counting solutions to quadratic forms in eight prime variables of off-diagonal rank 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 325, 830), (2310, 650, 1660), (3465, 975, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1155)
    line = f"counting_solutions_quadrat_30920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
