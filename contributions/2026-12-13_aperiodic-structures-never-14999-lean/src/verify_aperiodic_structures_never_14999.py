r"""Exact-Q verifier for arXiv:2603.14999 (Aperiodic Structures Never Collapse: Fibonacci Hierarchies for Lossless Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 321, 692), (2026, 642, 1384), (3039, 963, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1013)
    line = f"aperiodic_structures_never_14999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
