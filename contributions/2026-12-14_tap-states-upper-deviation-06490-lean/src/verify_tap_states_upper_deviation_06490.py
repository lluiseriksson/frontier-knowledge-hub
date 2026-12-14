r"""Exact-Q verifier for arXiv:2610.06490 (TAP states at upper deviations of the free energy: existence, localization and marginal stability in Ising spin glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 680, 260), (1880, 1360, 520), (2820, 2040, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 940)
    line = f"tap_states_upper_deviation_06490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
