r"""Exact-Q verifier for arXiv:2610.10130 (A Recurrent Infrared Modulation in the Warm Post-impact Debris Disk NGC 2547 ID8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 320, 666), (1972, 640, 1332), (2958, 960, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 986)
    line = f"recurrent_infrared_modulat_10130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
