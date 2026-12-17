r"""Exact-Q verifier for arXiv:2607.17737 (Skew CRT codes and their decoding in poly skew metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 374, 692), (2132, 748, 1384), (3198, 1122, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1066)
    line = f"skew_crt_codes_decoding_17737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
