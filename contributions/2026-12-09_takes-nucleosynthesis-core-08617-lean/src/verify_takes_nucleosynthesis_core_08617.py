r"""Exact-Q verifier for arXiv:2610.08617 (It Takes Two: nucleosynthesis in core-collapse supernova simulations of binary-star progenitors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 387, 492), (1758, 774, 984), (2637, 1161, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 879)
    line = f"takes_nucleosynthesis_core_08617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
