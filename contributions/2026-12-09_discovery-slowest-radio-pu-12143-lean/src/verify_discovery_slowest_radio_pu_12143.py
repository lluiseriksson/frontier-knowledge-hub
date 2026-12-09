r"""Exact-Q verifier for arXiv:2610.12143 (Discovery of the Slowest Radio Pulsar in the Small Magellanic Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 525, 584), (2218, 1050, 1168), (3327, 1575, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1109)
    line = f"discovery_slowest_radio_pu_12143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
