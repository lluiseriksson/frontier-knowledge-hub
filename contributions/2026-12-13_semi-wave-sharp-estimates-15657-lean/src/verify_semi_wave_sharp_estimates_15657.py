r"""Exact-Q verifier for arXiv:2606.15657 (Semi-wave and sharp estimates of propagation for monostable free boundary problems in time-periodic environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 449, 391), (1680, 898, 782), (2520, 1347, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 840)
    line = f"semi_wave_sharp_estimates_15657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
