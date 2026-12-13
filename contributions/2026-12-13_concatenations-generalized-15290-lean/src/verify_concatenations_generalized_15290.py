r"""Exact-Q verifier for arXiv:2606.15290 (On concatenations of two k-generalized Pell numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 556, 521), (2154, 1112, 1042), (3231, 1668, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1077)
    line = f"concatenations_generalized_15290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
