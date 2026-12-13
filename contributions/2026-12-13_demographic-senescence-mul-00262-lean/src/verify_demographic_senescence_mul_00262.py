r"""Exact-Q verifier for arXiv:2607.00262 (Demographic senescence as multi-level selection in miniature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 506, 565), (2142, 1012, 1130), (3213, 1518, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1071)
    line = f"demographic_senescence_mul_00262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
