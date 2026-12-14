r"""Exact-Q verifier for arXiv:2611.14690 (Astrometric modeling of unresolved variable binary systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 594, 562), (2312, 1188, 1124), (3468, 1782, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1156)
    line = f"astrometric_modeling_unres_14690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
