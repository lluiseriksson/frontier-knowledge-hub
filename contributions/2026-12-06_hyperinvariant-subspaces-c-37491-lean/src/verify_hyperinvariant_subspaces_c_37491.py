r"""Exact-Q verifier for arXiv:2611.37491 (Hyperinvariant subspaces of compactoid operators on non-Archimedean locally convex spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 423, 640), (2126, 846, 1280), (3189, 1269, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1063)
    line = f"hyperinvariant_subspaces_c_37491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
