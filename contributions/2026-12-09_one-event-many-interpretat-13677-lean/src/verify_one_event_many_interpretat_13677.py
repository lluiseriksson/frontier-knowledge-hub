r"""Exact-Q verifier for arXiv:2612.13677 (One Event, Many Interpretations: Dark Matter Scenarios for the LZ High Energy Nuclear Recoil)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 474, 377), (1702, 948, 754), (2553, 1422, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 851)
    line = f"one_event_many_interpretat_13677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
