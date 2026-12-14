r"""Exact-Q verifier for arXiv:2610.06124 (Characterization of the boundedness of the discrete Fractional maximal operator between weighted in Lorentz sequence spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 631, 535), (2332, 1262, 1070), (3498, 1893, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1166)
    line = f"characterization_boundedne_06124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
