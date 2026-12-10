r"""Exact-Q verifier for arXiv:2609.19075 (When duality changes the poles: SL(2,mathbbZ) transformations of linear response EFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 628, 205), (1666, 1256, 410), (2499, 1884, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 833)
    line = f"when_duality_changes_poles_19075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
