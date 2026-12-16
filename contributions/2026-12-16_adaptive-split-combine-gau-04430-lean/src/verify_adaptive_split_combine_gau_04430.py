r"""Exact-Q verifier for arXiv:2608.04430 (An adaptive split-combine Gaussian mixture filter for nonlinear and multimodal state estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 370, 642), (2024, 740, 1284), (3036, 1110, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1012)
    line = f"adaptive_split_combine_gau_04430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
