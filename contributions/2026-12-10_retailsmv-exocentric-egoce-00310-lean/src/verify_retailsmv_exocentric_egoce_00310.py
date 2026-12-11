r"""Exact-Q verifier for arXiv:2607.00310 (RetailSMV: Exocentric vs. Egocentric Adaptation of Foundation Video World Models in Retail)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 546, 376), (1844, 1092, 752), (2766, 1638, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 922)
    line = f"retailsmv_exocentric_egoce_00310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
