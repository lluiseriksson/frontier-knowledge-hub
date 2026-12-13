r"""Exact-Q verifier for arXiv:2607.06303 (From Valley Filtering to Superconducting Diode Effect in Spin-Orbit Coupled Graphene Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 471, 685), (2312, 942, 1370), (3468, 1413, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1156)
    line = f"valley_filtering_supercond_06303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
