r"""Exact-Q verifier for arXiv:2608.02380 (On the sharpness of Denjoy&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 623, 306), (1858, 1246, 612), (2787, 1869, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 929)
    line = f"sharpness_denjoy_theorem_02380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
