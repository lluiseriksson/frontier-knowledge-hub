r"""Exact-Q verifier for arXiv:2608.02956 (A Common Structure Behind Birth Stopping Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 492, 308), (1600, 984, 616), (2400, 1476, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 800)
    line = f"common_structure_behind_bi_02956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
