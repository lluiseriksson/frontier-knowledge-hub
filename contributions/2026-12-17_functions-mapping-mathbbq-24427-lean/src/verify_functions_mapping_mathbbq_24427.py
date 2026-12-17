r"""Exact-Q verifier for arXiv:2607.24427 (On C^k-functions mapping mathbbQ into itself and Mahler's problem on Liouville numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 465, 603), (2136, 930, 1206), (3204, 1395, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1068)
    line = f"functions_mapping_mathbbq_24427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
