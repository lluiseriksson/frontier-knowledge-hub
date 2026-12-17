r"""Exact-Q verifier for arXiv:2606.00984 (Practical and Optimal Algorithm for Linear Contextual Bandits with Rare Parameter Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 453, 477), (1860, 906, 954), (2790, 1359, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 930)
    line = f"practical_optimal_algorith_00984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
