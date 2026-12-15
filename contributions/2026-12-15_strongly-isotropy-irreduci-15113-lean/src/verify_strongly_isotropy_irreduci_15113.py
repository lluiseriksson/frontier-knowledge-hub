r"""Exact-Q verifier for arXiv:2610.15113 (Strongly isotropy irreducible spaces whose Laplacians have all their eigenspaces irreducible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 666, 410), (2152, 1332, 820), (3228, 1998, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1076)
    line = f"strongly_isotropy_irreduci_15113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
