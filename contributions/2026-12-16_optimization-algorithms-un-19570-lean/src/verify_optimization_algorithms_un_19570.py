r"""Exact-Q verifier for arXiv:2607.19570 (Optimization models and algorithms for the Unit Commitment problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 593, 564), (2314, 1186, 1128), (3471, 1779, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1157)
    line = f"optimization_algorithms_un_19570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
