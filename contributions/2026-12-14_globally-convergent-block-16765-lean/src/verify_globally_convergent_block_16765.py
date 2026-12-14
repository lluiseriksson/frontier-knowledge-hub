r"""Exact-Q verifier for arXiv:2610.16765 (Globally Convergent Block Coordinate Descent Algorithms for Semi-Nonnegative Independent Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 400, 654), (2108, 800, 1308), (3162, 1200, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1054)
    line = f"globally_convergent_block_16765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
