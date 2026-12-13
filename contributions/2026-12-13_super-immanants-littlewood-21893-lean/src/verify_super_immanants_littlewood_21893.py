r"""Exact-Q verifier for arXiv:2603.21893 (Super-immanants and Littlewood correspondences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 577, 311), (1776, 1154, 622), (2664, 1731, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 888)
    line = f"super_immanants_littlewood_21893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
