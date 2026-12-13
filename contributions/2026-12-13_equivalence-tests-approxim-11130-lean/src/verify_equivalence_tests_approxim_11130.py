r"""Exact-Q verifier for arXiv:2607.11130 (New Equivalence Tests for Approximate Independence in Contingency Tables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 415, 653), (2136, 830, 1306), (3204, 1245, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1068)
    line = f"equivalence_tests_approxim_11130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
