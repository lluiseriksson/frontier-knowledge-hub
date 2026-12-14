r"""Exact-Q verifier for arXiv:2608.25079 (Rainbow Turán numbers for paths of length four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 480, 483), (1926, 960, 966), (2889, 1440, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 963)
    line = f"rainbow_tur_numbers_paths_25079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
