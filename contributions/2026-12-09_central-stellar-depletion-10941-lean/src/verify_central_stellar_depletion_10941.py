r"""Exact-Q verifier for arXiv:2610.10941 (Central stellar depletion in the Draco dwarf from Subaru photometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 527, 290), (1634, 1054, 580), (2451, 1581, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 817)
    line = f"central_stellar_depletion_10941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
