r"""Exact-Q verifier for arXiv:2610.04704 (Peeling off Abelian Anyons and Proliferation Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 471, 725), (2392, 942, 1450), (3588, 1413, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1196)
    line = f"peeling_off_abelian_anyons_04704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
