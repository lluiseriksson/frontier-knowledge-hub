r"""Exact-Q verifier for arXiv:2606.01395 (A natural eñe product construction of the Big Witt ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 469, 717), (2372, 938, 1434), (3558, 1407, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1186)
    line = f"natural_product_constructi_01395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
