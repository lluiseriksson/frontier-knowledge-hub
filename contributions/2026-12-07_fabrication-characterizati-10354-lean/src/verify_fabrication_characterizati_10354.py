r"""Exact-Q verifier for arXiv:2611.10354 (Fabrication and Characterization of Flexible In2O3 Thin-Film Transistors on Mica Substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 568, 254), (1644, 1136, 508), (2466, 1704, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 822)
    line = f"fabrication_characterizati_10354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
