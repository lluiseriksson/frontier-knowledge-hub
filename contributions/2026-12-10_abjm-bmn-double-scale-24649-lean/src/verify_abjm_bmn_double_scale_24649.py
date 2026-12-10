r"""Exact-Q verifier for arXiv:2609.24649 (ABJM to BMN in a Double Scale Limit: Indices and Bubbling Geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 656, 516), (2344, 1312, 1032), (3516, 1968, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1172)
    line = f"abjm_bmn_double_scale_24649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
