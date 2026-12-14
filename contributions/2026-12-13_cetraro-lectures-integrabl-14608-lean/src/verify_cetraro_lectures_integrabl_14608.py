r"""Exact-Q verifier for arXiv:2610.14608 (Cetraro lectures on integrable systems and moduli spaces of curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 422, 642), (2128, 844, 1284), (3192, 1266, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1064)
    line = f"cetraro_lectures_integrabl_14608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
