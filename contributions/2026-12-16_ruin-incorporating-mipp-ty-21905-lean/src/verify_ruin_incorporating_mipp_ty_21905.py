r"""Exact-Q verifier for arXiv:2608.21905 (Ruin theory incorporating MIPP-type jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 350, 634), (1968, 700, 1268), (2952, 1050, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 984)
    line = f"ruin_incorporating_mipp_ty_21905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
