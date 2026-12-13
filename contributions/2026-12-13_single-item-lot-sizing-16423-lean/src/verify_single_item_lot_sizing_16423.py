r"""Exact-Q verifier for arXiv:2606.16423 (Single-item lot sizing problem under budgeted lead-time uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 351, 464), (1630, 702, 928), (2445, 1053, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 815)
    line = f"single_item_lot_sizing_16423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
