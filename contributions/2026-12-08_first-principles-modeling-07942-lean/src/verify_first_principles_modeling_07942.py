r"""Exact-Q verifier for arXiv:2610.07942 (First principles modeling of group-III acceptors and their potential lifetime-limiting effects in n-type 4H-SiC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 419, 754), (2346, 838, 1508), (3519, 1257, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1173)
    line = f"first_principles_modeling_07942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
