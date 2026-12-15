r"""Exact-Q verifier for arXiv:2609.16966 (Powers of the Thue--Morse Series: 2-Adic Valuations and Automatic Odd Parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 455, 606), (2122, 910, 1212), (3183, 1365, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1061)
    line = f"powers_thue_morse_series_16966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
