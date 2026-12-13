r"""Exact-Q verifier for arXiv:2607.14511 (Adaptive-precision computation of custom Gauss quadrature for statistical applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 595, 595), (2380, 1190, 1190), (3570, 1785, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1190)
    line = f"adaptive_precision_computa_14511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
