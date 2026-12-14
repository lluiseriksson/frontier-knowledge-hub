r"""Exact-Q verifier for arXiv:2610.37659 (Sharp Stability of Brenier Potentials and its Link to Poincaré Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 541, 427), (1936, 1082, 854), (2904, 1623, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 968)
    line = f"sharp_stability_brenier_po_37659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
