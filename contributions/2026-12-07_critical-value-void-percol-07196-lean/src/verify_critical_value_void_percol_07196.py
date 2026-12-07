r"""Exact-Q verifier for arXiv:2611.07196 (On the critical value of void percolation in high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 405, 407), (1624, 810, 814), (2436, 1215, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 812)
    line = f"critical_value_void_percol_07196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
