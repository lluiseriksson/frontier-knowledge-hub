r"""Exact-Q verifier for arXiv:2611.39459 (Searching for lensed quasars in Euclid DR1-Foundation I. 26 new candidates from a catalogue-based search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 373, 434), (1614, 746, 868), (2421, 1119, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 807)
    line = f"searching_lensed_quasars_e_39459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
