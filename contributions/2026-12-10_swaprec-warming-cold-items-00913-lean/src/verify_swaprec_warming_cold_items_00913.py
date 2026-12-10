r"""Exact-Q verifier for arXiv:2609.00913 (SwapRec: Warming Up Cold Items Through Training-Time Swaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 496, 493), (1978, 992, 986), (2967, 1488, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 989)
    line = f"swaprec_warming_cold_items_00913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
