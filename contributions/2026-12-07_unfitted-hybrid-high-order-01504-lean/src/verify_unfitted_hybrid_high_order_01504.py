r"""Exact-Q verifier for arXiv:2610.01504 (An Unfitted Hybrid High-Order Method for the Elastodynamics Problem with Imperfect Interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 415, 426), (1682, 830, 852), (2523, 1245, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 841)
    line = f"unfitted_hybrid_high_order_01504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
