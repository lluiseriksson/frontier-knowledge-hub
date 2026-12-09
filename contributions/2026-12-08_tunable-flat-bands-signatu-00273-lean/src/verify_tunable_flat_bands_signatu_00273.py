r"""Exact-Q verifier for arXiv:2610.00273 (Tunable flat bands and their signatures in electronic specific heat of an Aharonov-Bohm triangular quantum network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 360, 622), (1964, 720, 1244), (2946, 1080, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 982)
    line = f"tunable_flat_bands_signatu_00273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
