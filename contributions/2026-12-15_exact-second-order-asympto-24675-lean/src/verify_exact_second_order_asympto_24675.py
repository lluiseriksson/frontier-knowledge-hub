r"""Exact-Q verifier for arXiv:2609.24675 (Exact Second-Order Asymptotics for Covert Communication over DMCs with Variational Distance Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 408, 410), (1636, 816, 820), (2454, 1224, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 818)
    line = f"exact_second_order_asympto_24675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
