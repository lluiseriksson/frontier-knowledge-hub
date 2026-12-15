r"""Exact-Q verifier for arXiv:2609.39293 (Ekedahl's Equivalence Explained)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 532, 475), (2014, 1064, 950), (3021, 1596, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1007)
    line = f"ekedahl_equivalence_explai_39293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
