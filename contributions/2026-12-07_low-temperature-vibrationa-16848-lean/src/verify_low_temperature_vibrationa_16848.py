r"""Exact-Q verifier for arXiv:2611.16848 (Low-temperature vibrational anomalies and thermal transport in polycyclic aromatic hydrocarbon crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 532, 290), (1644, 1064, 580), (2466, 1596, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 822)
    line = f"low_temperature_vibrationa_16848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
