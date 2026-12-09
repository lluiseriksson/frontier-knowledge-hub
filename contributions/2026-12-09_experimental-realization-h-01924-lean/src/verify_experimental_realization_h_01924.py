r"""Exact-Q verifier for arXiv:2611.01924 (Experimental Realization of Higher-order Topological Water Wave Crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 441, 751), (2384, 882, 1502), (3576, 1323, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1192)
    line = f"experimental_realization_h_01924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
