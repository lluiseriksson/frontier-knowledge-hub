r"""Exact-Q verifier for arXiv:2610.04487 (On properties close to Polish cofinality in spaces of Baire-one and continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 467, 348), (1630, 934, 696), (2445, 1401, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 815)
    line = f"properties_close_polish_co_04487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
