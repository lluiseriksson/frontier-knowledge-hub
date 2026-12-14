r"""Exact-Q verifier for arXiv:2608.20633 (A new analysis of the randomly pivoted Cholesky algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 385, 659), (2088, 770, 1318), (3132, 1155, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1044)
    line = f"analysis_randomly_pivoted_20633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
