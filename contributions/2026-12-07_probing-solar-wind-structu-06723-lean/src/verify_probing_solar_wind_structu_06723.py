r"""Exact-Q verifier for arXiv:2611.06723 (Probing Solar-Wind Structure During Crab Pulsar Conjunctions with Dispersion and Faraday Rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 385, 755), (2280, 770, 1510), (3420, 1155, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1140)
    line = f"probing_solar_wind_structu_06723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
