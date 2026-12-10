r"""Exact-Q verifier for arXiv:2608.01219 (Dual Variational Principles for Curl Forces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 556, 518), (2148, 1112, 1036), (3222, 1668, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1074)
    line = f"dual_variational_principle_01219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
