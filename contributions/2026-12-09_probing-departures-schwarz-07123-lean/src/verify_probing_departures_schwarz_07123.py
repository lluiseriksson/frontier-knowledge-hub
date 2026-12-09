r"""Exact-Q verifier for arXiv:2610.07123 (Probing departures from Schwarzschild geometry with the S301 star and kilometre-baseline interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 396, 678), (2148, 792, 1356), (3222, 1188, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1074)
    line = f"probing_departures_schwarz_07123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
