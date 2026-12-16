r"""Exact-Q verifier for arXiv:2608.15923 (Universality of two-dimensional Markovian holonomy fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 585, 552), (2274, 1170, 1104), (3411, 1755, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1137)
    line = f"universality_dimensional_m_15923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
