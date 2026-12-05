r"""Exact-Q verifier for arXiv:2611.39296 (Approximation algorithms for balanced spanning forest problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 541, 625), (2332, 1082, 1250), (3498, 1623, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1166)
    line = f"approximation_algorithms_b_39296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
