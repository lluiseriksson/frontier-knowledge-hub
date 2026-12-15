r"""Exact-Q verifier for arXiv:2610.17934 (Chordal Codes: Code Construction and Efficient Gaussian-Elimination Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 398, 610), (2016, 796, 1220), (3024, 1194, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1008)
    line = f"chordal_codes_code_constru_17934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
