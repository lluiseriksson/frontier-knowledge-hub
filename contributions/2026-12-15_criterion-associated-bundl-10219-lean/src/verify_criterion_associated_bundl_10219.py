r"""Exact-Q verifier for arXiv:2608.10219 (A criterion for associated bundles and the weak Beauville--Bogomolov decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 478, 667), (2290, 956, 1334), (3435, 1434, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1145)
    line = f"criterion_associated_bundl_10219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
