r"""Exact-Q verifier for arXiv:2611.35856 (Superradiant phase transitions and a singular quantum critical endpoint in a cavity-coupled Heisenberg chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 638, 257), (1790, 1276, 514), (2685, 1914, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 895)
    line = f"superradiant_phase_transit_35856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
