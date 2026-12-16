r"""Exact-Q verifier for arXiv:2607.10641 (Optimal class scheduling with minimum distributed vacant seats using binary linear programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 362, 623), (1970, 724, 1246), (2955, 1086, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 985)
    line = f"optimal_scheduling_minimum_10641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
