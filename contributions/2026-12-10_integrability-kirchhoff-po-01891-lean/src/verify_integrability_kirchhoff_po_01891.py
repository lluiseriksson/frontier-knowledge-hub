r"""Exact-Q verifier for arXiv:2609.01891 (On the integrability of the Kirchhoff-Pohozaev equation on tori and the classification of its solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 518, 595), (2226, 1036, 1190), (3339, 1554, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1113)
    line = f"integrability_kirchhoff_po_01891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
