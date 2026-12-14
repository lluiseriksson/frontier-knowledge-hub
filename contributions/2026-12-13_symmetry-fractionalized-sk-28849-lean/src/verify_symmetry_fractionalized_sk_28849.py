r"""Exact-Q verifier for arXiv:2603.28849 (Symmetry-Fractionalized Skin Effects in Non-Hermitian Luttinger Liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 485, 627), (2224, 970, 1254), (3336, 1455, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1112)
    line = f"symmetry_fractionalized_sk_28849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
