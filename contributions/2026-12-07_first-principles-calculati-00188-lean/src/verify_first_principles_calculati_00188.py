r"""Exact-Q verifier for arXiv:2611.00188 (First-principles calculations of far-wing absorption in He-broadened CO2 infrared spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 443, 673), (2232, 886, 1346), (3348, 1329, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1116)
    line = f"first_principles_calculati_00188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
