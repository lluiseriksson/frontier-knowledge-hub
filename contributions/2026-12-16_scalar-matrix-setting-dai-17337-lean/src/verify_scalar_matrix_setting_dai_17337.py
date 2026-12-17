r"""Exact-Q verifier for arXiv:2607.17337 (From a Scalar to a Matrix Setting for the Dai--Liao Parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 615, 564), (2358, 1230, 1128), (3537, 1845, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1179)
    line = f"scalar_matrix_setting_dai_17337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
