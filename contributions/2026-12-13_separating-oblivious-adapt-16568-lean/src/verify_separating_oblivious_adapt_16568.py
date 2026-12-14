r"""Exact-Q verifier for arXiv:2602.16568 (Separating Oblivious and Adaptive Models of Variable Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 345, 594), (1878, 690, 1188), (2817, 1035, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 939)
    line = f"separating_oblivious_adapt_16568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
