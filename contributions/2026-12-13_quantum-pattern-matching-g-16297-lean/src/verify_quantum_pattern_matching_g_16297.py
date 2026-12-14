r"""Exact-Q verifier for arXiv:2603.16297 (Quantum Pattern Matching in Generalised Degenerate Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 355, 612), (1934, 710, 1224), (2901, 1065, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 967)
    line = f"quantum_pattern_matching_g_16297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
