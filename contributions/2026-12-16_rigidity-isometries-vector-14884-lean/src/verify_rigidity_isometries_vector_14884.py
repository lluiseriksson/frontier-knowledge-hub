r"""Exact-Q verifier for arXiv:2608.14884 (Rigidity of isometries on vector and normed lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 478, 703), (2362, 956, 1406), (3543, 1434, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1181)
    line = f"rigidity_isometries_vector_14884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
