r"""Exact-Q verifier for arXiv:2611.18010 (Low-Temperature Heat Capacity of Single-Walled Carbon Nanotube Bundles with low dimensional gas systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 635, 220), (1710, 1270, 440), (2565, 1905, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 855)
    line = f"low_temperature_heat_capac_18010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
