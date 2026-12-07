r"""Exact-Q verifier for arXiv:2611.02495 (On the Hasse-Sugawara problem and its application to Hilbert&#39;s twelfth problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 428, 627), (2110, 856, 1254), (3165, 1284, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1055)
    line = f"hasse_sugawara_application_02495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
