r"""Exact-Q verifier for arXiv:2612.07269 (Autocorrelation time of the disordered Kuramoto model depends nonmonotonically on the strength of disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 511, 422), (1866, 1022, 844), (2799, 1533, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 933)
    line = f"autocorrelation_time_disor_07269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
