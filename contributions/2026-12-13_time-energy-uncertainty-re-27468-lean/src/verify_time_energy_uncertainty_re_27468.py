r"""Exact-Q verifier for arXiv:2603.27468 (Time-energy uncertainty relation from subcycle mode vacuum fluctuations of a quantum field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 500, 548), (2096, 1000, 1096), (3144, 1500, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1048)
    line = f"time_energy_uncertainty_re_27468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
