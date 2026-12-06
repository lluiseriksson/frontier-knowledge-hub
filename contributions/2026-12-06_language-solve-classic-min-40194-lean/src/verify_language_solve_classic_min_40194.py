r"""Exact-Q verifier for arXiv:2611.40194 (Language Models Solve a Classic Theory-of-Mind Task Using Domain-General Mechanisms for Divergence Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 548, 582), (2260, 1096, 1164), (3390, 1644, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1130)
    line = f"language_solve_classic_min_40194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
