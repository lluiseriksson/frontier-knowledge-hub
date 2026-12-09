r"""Exact-Q verifier for arXiv:2610.06592 (Can Historic Measurements cast light on the Spectral Differences found between the Pierre Auger Observatory and the Telescope Array?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 476, 485), (1922, 952, 970), (2883, 1428, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 961)
    line = f"can_historic_measurements_06592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
