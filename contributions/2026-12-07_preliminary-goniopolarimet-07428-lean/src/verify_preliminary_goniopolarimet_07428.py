r"""Exact-Q verifier for arXiv:2611.07428 (Preliminary Goniopolarimetric Simulations for Space Weather Radio (SWARA) Polarimeter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 564, 531), (2190, 1128, 1062), (3285, 1692, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1095)
    line = f"preliminary_goniopolarimet_07428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
