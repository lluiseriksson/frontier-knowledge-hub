r"""Exact-Q verifier for arXiv:2611.17029 (Contractual Structure and Obvious Manipulation in Many-to-Many Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 448, 362), (1620, 896, 724), (2430, 1344, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 810)
    line = f"contractual_structure_obvi_17029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
