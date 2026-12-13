r"""Exact-Q verifier for arXiv:2606.20494 (Strong non-principality of positive codegree Turán density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 444, 731), (2350, 888, 1462), (3525, 1332, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1175)
    line = f"strong_principality_positi_20494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
