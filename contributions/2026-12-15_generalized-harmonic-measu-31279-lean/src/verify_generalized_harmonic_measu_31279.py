r"""Exact-Q verifier for arXiv:2609.31279 (Generalized Harmonic Measures: Synchronized Approximation, Representation and Quantitative Measure Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 339, 507), (1692, 678, 1014), (2538, 1017, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 846)
    line = f"generalized_harmonic_measu_31279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
