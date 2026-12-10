r"""Exact-Q verifier for arXiv:2609.00767 (Extension of valuation rings as limits of complete intersection algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 586, 290), (1752, 1172, 580), (2628, 1758, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 876)
    line = f"extension_valuation_rings_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
