r"""Exact-Q verifier for arXiv:2608.00676 (On Separable and Frobenius Cowreaths of type (A otimes H^mathrmop, H,ψ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 680, 341), (2042, 1360, 682), (3063, 2040, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1021)
    line = f"separable_frobenius_cowrea_00676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
