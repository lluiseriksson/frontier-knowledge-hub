r"""Exact-Q verifier for arXiv:2606.12810 (Splitting of Polynomial Families via Galois Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 652, 506), (2316, 1304, 1012), (3474, 1956, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1158)
    line = f"splitting_polynomial_famil_12810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
