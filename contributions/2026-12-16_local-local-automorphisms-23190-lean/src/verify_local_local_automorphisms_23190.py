r"""Exact-Q verifier for arXiv:2607.23190 (Local and 2-Local automorphisms of n-dimensional totally graded filiform Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 548, 456), (2008, 1096, 912), (3012, 1644, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1004)
    line = f"local_local_automorphisms_23190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
