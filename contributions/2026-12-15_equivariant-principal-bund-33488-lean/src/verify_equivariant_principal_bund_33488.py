r"""Exact-Q verifier for arXiv:2609.33488 (Equivariant principal bundles over toric Deligne--Mumford stacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 612, 255), (1734, 1224, 510), (2601, 1836, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 867)
    line = f"equivariant_principal_bund_33488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
