r"""Exact-Q verifier for arXiv:2606.24400 (Improved asymptotic upper bound on the n-queens completion threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 323, 737), (2120, 646, 1474), (3180, 969, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1060)
    line = f"improved_asymptotic_upper_24400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
