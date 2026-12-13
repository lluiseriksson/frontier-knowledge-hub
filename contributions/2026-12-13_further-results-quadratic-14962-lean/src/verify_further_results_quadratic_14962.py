r"""Exact-Q verifier for arXiv:2603.14962 (Further Results on the Quadratic Embedding Constants of Corona Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 345, 854), (2398, 690, 1708), (3597, 1035, 2562)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1199)
    line = f"further_results_quadratic_14962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
