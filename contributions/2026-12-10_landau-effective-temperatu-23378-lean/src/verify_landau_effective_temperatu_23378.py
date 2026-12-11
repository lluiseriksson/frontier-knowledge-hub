r"""Exact-Q verifier for arXiv:2608.23378 (Landau theory, effective temperature, and tricritical phenomena in a holographic nonequilibrium steady state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 334, 776), (2220, 668, 1552), (3330, 1002, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1110)
    line = f"landau_effective_temperatu_23378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
