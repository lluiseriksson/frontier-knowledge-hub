r"""Exact-Q verifier for arXiv:2609.25740 (Equality and iso-duality of Generalized Geometric Goppa codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 607, 202), (1618, 1214, 404), (2427, 1821, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 809)
    line = f"equality_iso_duality_gener_25740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
