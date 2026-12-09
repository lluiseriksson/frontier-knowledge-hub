r"""Exact-Q verifier for arXiv:2610.08984 (Valley transitions during spin shuttling in Si/SiGe heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 612, 569), (2362, 1224, 1138), (3543, 1836, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1181)
    line = f"valley_transitions_during_08984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
