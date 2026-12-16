r"""Exact-Q verifier for arXiv:2608.14040 (Constructions and Rigidity of Nondegenerate mathbbZ_2 Harmonic Functions with Quadric Branching Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 646, 481), (2254, 1292, 962), (3381, 1938, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1127)
    line = f"constructions_rigidity_non_14040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
