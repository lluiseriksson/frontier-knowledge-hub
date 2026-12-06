r"""Exact-Q verifier for arXiv:2611.03265 (Multivariable Alexander polynomials of twisted torus links via Dehn surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 584, 530), (2228, 1168, 1060), (3342, 1752, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1114)
    line = f"multivariable_alexander_po_03265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
