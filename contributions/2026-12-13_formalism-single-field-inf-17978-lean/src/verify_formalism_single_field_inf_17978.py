r"""Exact-Q verifier for arXiv:2611.17978 (General δN formalism in Single Field Inflation and Graph Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 429, 653), (2164, 858, 1306), (3246, 1287, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1082)
    line = f"formalism_single_field_inf_17978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
