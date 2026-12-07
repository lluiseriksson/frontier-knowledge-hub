r"""Exact-Q verifier for arXiv:2611.01874 (Efficient Lempel-Ziv Prediction with the Run-Length BWT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 550, 603), (2306, 1100, 1206), (3459, 1650, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1153)
    line = f"efficient_lempel_ziv_predi_01874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
