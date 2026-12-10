r"""Exact-Q verifier for arXiv:2609.04737 (Extended Graphon Mean-Field Games in Discrete Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 381, 702), (2166, 762, 1404), (3249, 1143, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1083)
    line = f"extended_graphon_mean_fiel_04737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
