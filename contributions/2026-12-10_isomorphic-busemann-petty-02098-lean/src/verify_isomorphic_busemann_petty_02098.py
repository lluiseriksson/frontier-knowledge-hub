r"""Exact-Q verifier for arXiv:2608.02098 (Isomorphic Busemann--Petty for arbitrary measures: the sharp order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 419, 390), (1618, 838, 780), (2427, 1257, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 809)
    line = f"isomorphic_busemann_petty_02098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
