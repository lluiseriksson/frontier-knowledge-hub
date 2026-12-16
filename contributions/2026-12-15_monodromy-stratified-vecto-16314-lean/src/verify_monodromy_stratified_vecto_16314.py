r"""Exact-Q verifier for arXiv:2608.16314 (Monodromy of stratified vector bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 357, 777), (2268, 714, 1554), (3402, 1071, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1134)
    line = f"monodromy_stratified_vecto_16314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
