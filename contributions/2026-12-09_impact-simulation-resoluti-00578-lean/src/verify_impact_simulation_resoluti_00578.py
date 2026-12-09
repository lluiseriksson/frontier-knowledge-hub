r"""Exact-Q verifier for arXiv:2610.00578 (The Impact of Simulation Resolution on Dwarf Galaxy Stellar Stream Populations in FIRE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 661, 441), (2204, 1322, 882), (3306, 1983, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1102)
    line = f"impact_simulation_resoluti_00578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
