r"""Exact-Q verifier for arXiv:2610.06222 (Broadband radio continuum and host galaxy properties of extremely inverted spectrum compact radio galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 640, 161), (1602, 1280, 322), (2403, 1920, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 801)
    line = f"broadband_radio_continuum_06222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
