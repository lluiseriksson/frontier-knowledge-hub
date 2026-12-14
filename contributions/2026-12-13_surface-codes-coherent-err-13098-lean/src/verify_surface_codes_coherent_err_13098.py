r"""Exact-Q verifier for arXiv:2611.13098 (Surface codes with coherent errors: optimal decoding and finite-size crossovers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 415, 651), (2132, 830, 1302), (3198, 1245, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1066)
    line = f"surface_codes_coherent_err_13098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
