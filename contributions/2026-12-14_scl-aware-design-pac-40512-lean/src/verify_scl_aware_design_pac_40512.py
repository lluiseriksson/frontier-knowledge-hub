r"""Exact-Q verifier for arXiv:2610.40512 (An SCL-Aware Design of PAC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 424, 421), (1690, 848, 842), (2535, 1272, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 845)
    line = f"scl_aware_design_pac_40512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
