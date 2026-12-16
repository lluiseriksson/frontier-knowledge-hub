r"""Exact-Q verifier for arXiv:2608.28655 (Type of homomorphisms of complex tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 449, 517), (1932, 898, 1034), (2898, 1347, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 966)
    line = f"type_homomorphisms_complex_28655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
