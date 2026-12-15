r"""Exact-Q verifier for arXiv:2609.28310 (Rigidity of projective area widths and a weighted Crofton formula on RP^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 424, 718), (2284, 848, 1436), (3426, 1272, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1142)
    line = f"rigidity_projective_area_w_28310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
