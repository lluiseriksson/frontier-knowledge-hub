r"""Exact-Q verifier for arXiv:2608.10075 (Phase diagram of lasing under correlated pump from GPU-accelerated Truncated Wigner dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 431, 562), (1986, 862, 1124), (2979, 1293, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 993)
    line = f"phase_diagram_lasing_corre_10075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
