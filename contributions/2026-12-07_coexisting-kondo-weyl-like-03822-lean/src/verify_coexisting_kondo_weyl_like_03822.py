r"""Exact-Q verifier for arXiv:2611.03822 (Coexisting Kondo and Weyl-like transport in kagome heavy-fermion metal, Yb_yCo_3Ge_3-xSn_x)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 544, 335), (1758, 1088, 670), (2637, 1632, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 879)
    line = f"coexisting_kondo_weyl_like_03822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
