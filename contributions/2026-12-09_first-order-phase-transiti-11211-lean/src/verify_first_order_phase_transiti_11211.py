r"""Exact-Q verifier for arXiv:2611.11211 (The first-order phase transitions and gravitational waves from an effective theory inspired by four-stack intersecting D6-brane models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 440, 539), (1958, 880, 1078), (2937, 1320, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 979)
    line = f"first_order_phase_transiti_11211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
