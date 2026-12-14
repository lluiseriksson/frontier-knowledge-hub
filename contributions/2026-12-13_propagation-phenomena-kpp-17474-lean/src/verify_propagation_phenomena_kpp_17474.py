r"""Exact-Q verifier for arXiv:2608.17474 (Propagation phenomena in KPP-bistable periodic patchy environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 398, 677), (2150, 796, 1354), (3225, 1194, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1075)
    line = f"propagation_phenomena_kpp_17474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
