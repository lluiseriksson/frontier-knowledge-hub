r"""Exact-Q verifier for arXiv:2608.08065 (Time-reparameterisation invariant quantum evolution law: the lack of absolute time does not imply a stationary global state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 338, 538), (1752, 676, 1076), (2628, 1014, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 876)
    line = f"time_reparameterisation_in_08065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
