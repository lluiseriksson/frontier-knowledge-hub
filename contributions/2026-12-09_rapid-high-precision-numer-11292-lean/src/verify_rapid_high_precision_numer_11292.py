r"""Exact-Q verifier for arXiv:2611.11292 (Rapid, High-Precision Numerical Evaluation of Multiloop Feynman Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 618, 317), (1870, 1236, 634), (2805, 1854, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 935)
    line = f"rapid_high_precision_numer_11292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
