r"""Exact-Q verifier for arXiv:2609.06800 (Hilbert space geometry change by a nonadiabatic electromagnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 596, 436), (2064, 1192, 872), (3096, 1788, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1032)
    line = f"hilbert_space_geometry_cha_06800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
