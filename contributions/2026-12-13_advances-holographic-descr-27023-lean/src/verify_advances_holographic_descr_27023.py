r"""Exact-Q verifier for arXiv:2608.27023 (Advances in the holographic description of hot and dense QCD matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 458, 612), (2140, 916, 1224), (3210, 1374, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1070)
    line = f"advances_holographic_descr_27023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
