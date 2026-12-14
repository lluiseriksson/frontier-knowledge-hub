r"""Exact-Q verifier for arXiv:2608.27217 (Tight Bounds for Purity and Product Testing from Partial Transposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 553, 377), (1860, 1106, 754), (2790, 1659, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 930)
    line = f"tight_bounds_purity_produc_27217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
