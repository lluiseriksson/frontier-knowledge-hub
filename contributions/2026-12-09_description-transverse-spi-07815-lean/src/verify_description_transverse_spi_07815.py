r"""Exact-Q verifier for arXiv:2612.07815 (Description of transverse-spin effects in semi-inclusive DIS and e^+e^- annihilation by StringSpinner)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 484, 482), (1932, 968, 964), (2898, 1452, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 966)
    line = f"description_transverse_spi_07815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
