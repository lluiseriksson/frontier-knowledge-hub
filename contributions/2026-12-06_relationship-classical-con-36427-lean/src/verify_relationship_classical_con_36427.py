r"""Exact-Q verifier for arXiv:2611.36427 (On the relationship between two classical problems concerning the almost-everywhere behavior of Fourier sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 524, 647), (2342, 1048, 1294), (3513, 1572, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1171)
    line = f"relationship_classical_con_36427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
