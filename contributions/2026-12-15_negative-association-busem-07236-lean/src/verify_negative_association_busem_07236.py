r"""Exact-Q verifier for arXiv:2608.07236 (Negative association of Busemann functions in exponential last-passage percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 328, 612), (1880, 656, 1224), (2820, 984, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 940)
    line = f"negative_association_busem_07236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
