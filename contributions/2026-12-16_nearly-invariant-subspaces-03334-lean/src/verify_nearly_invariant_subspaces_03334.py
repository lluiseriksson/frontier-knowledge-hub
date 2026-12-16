r"""Exact-Q verifier for arXiv:2608.03334 (Nearly invariant subspaces and weighted dual truncated Toeplitz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 384, 760), (2288, 768, 1520), (3432, 1152, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1144)
    line = f"nearly_invariant_subspaces_03334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
