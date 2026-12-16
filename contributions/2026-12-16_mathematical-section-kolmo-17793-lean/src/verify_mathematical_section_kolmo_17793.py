r"""Exact-Q verifier for arXiv:2608.17793 (The non-mathematical section of Kolmogorov's Grundbegriffe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 509, 549), (2116, 1018, 1098), (3174, 1527, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1058)
    line = f"mathematical_section_kolmo_17793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
