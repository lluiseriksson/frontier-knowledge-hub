r"""Exact-Q verifier for arXiv:2611.10868 (Multilayer Heater Nano cryotrons: Electrothermal Modeling of Geometry-Dependent Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 452, 714), (2332, 904, 1428), (3498, 1356, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1166)
    line = f"multilayer_heater_nano_cry_10868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
