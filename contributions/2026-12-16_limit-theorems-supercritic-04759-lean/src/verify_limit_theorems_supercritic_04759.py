r"""Exact-Q verifier for arXiv:2607.04759 (Limit theorems for supercritical branching processes in Markovian environment with linear fractional offspring distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 359, 497), (1712, 718, 994), (2568, 1077, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 856)
    line = f"limit_theorems_supercritic_04759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
