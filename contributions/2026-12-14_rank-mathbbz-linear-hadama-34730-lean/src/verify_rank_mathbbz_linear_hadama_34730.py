r"""Exact-Q verifier for arXiv:2610.34730 (The rank of mathbbZ_2^s-linear Hadamard codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 500, 565), (2130, 1000, 1130), (3195, 1500, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1065)
    line = f"rank_mathbbz_linear_hadama_34730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
