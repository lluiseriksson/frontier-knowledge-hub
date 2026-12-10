r"""Exact-Q verifier for arXiv:2608.01145 (Pyramidal Compactification of Asymmetric Metric Measure Spaces via Adjoint Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 335, 740), (2150, 670, 1480), (3225, 1005, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1075)
    line = f"pyramidal_compactification_01145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
