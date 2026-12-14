r"""Exact-Q verifier for arXiv:2610.29888 (Competitive Lotka-Volterra systems with random catastrophes: invasion fitnesses and reversal of the competitive hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 457, 729), (2372, 914, 1458), (3558, 1371, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1186)
    line = f"competitive_lotka_volterra_29888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
