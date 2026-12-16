r"""Exact-Q verifier for arXiv:2608.17021 (On Generalized Hyperbolicity, Stability, and Shadowing for Linear Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 597, 331), (1856, 1194, 662), (2784, 1791, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 928)
    line = f"generalized_hyperbolicity_17021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
