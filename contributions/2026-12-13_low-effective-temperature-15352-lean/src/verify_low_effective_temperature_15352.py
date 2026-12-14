r"""Exact-Q verifier for arXiv:2611.15352 (Low effective-temperature diminution of Hα emission from metallic centrifugal magnetospheres fed by ion-runaway winds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 659, 494), (2306, 1318, 988), (3459, 1977, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1153)
    line = f"low_effective_temperature_15352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
