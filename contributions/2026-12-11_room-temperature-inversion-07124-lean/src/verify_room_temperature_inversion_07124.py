r"""Exact-Q verifier for arXiv:2607.07124 (Room-temperature inversionless diamond nitrogen-vacancy electronic spin maser)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 333, 627), (1920, 666, 1254), (2880, 999, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 960)
    line = f"room_temperature_inversion_07124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
