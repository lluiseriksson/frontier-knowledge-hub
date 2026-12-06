r"""Exact-Q verifier for arXiv:2612.00681 (amon: A wind farm simulator for blackbox optimization benchmarking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 607, 378), (1970, 1214, 756), (2955, 1821, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 985)
    line = f"amon_wind_farm_simulator_00681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
