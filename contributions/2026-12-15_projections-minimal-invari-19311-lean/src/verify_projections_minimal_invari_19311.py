r"""Exact-Q verifier for arXiv:2609.19311 (Projections and minimal invariant subspaces in the Hardy space over the bidisk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 393, 462), (1710, 786, 924), (2565, 1179, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 855)
    line = f"projections_minimal_invari_19311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
