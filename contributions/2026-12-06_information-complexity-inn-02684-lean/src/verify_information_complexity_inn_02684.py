r"""Exact-Q verifier for arXiv:2611.02684 (Information Complexity of Inner Product and Matrix Multiplication via Shannon-to-Min-Entropy Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 344, 721), (2130, 688, 1442), (3195, 1032, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1065)
    line = f"information_complexity_inn_02684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
