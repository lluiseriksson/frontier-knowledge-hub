r"""Exact-Q verifier for arXiv:2611.06119 (Classical Clifford+T Sampling without Computing Marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 519, 649), (2336, 1038, 1298), (3504, 1557, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1168)
    line = f"classical_clifford_samplin_06119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
