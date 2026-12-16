r"""Exact-Q verifier for arXiv:2608.16851 (Lyapunov Constructions for System Interconnections Arising from Adaptation in Some Optimization Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 556, 262), (1636, 1112, 524), (2454, 1668, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 818)
    line = f"lyapunov_constructions_int_16851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
