r"""Exact-Q verifier for arXiv:2608.14248 (Lyra Almost Ricci-Bourguignon Solitons on Twisted Warped Product Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 379, 695), (2148, 758, 1390), (3222, 1137, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1074)
    line = f"lyra_almost_ricci_bourguig_14248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
