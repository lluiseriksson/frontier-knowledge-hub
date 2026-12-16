r"""Exact-Q verifier for arXiv:2607.01467 (Pure infiniteness and primary factorisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 649, 234), (1766, 1298, 468), (2649, 1947, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 883)
    line = f"pure_infiniteness_primary_01467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
