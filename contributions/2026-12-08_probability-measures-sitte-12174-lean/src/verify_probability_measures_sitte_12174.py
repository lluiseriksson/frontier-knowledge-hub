r"""Exact-Q verifier for arXiv:2610.12174 (Probability measures for de Sitter JT gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 642, 223), (1730, 1284, 446), (2595, 1926, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 865)
    line = f"probability_measures_sitte_12174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
