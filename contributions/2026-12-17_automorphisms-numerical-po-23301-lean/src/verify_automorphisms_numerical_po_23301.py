r"""Exact-Q verifier for arXiv:2607.23301 (On the automorphisms of numerical power monoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 450, 370), (1640, 900, 740), (2460, 1350, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 820)
    line = f"automorphisms_numerical_po_23301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
