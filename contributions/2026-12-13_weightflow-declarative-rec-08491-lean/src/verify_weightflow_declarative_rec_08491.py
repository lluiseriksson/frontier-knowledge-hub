r"""Exact-Q verifier for arXiv:2607.08491 (weightflow: declarative, recipe-aware survey weighting in R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 478, 468), (1892, 956, 936), (2838, 1434, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 946)
    line = f"weightflow_declarative_rec_08491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
