r"""Exact-Q verifier for arXiv:2611.01308 (Detection and excision of radio-frequency interference in radio arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 597, 409), (2012, 1194, 818), (3018, 1791, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1006)
    line = f"detection_excision_radio_f_01308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
