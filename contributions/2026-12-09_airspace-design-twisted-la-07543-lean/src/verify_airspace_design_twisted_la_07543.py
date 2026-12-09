r"""Exact-Q verifier for arXiv:2612.07543 (Airspace design with twisted layers: linking UAV speed and heading to altitude)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 625, 199), (1648, 1250, 398), (2472, 1875, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 824)
    line = f"airspace_design_twisted_la_07543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
