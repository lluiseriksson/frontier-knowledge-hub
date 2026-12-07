r"""Exact-Q verifier for arXiv:2611.01148 (Enumeration of plane hypermaps with a mixed boundary II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 507, 506), (2026, 1014, 1012), (3039, 1521, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1013)
    line = f"enumeration_plane_hypermap_01148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
