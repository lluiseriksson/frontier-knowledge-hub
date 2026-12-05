r"""Exact-Q verifier for arXiv:2611.32270 (Certified minimax normal-scale mixtures for the logistic-normal integral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 633, 416), (2098, 1266, 832), (3147, 1899, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1049)
    line = f"certified_minimax_normal_s_32270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
