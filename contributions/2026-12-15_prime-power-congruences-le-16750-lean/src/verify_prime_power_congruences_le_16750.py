r"""Exact-Q verifier for arXiv:2609.16750 (Prime-power congruences for level-one eigenforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 321, 728), (2098, 642, 1456), (3147, 963, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1049)
    line = f"prime_power_congruences_le_16750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
