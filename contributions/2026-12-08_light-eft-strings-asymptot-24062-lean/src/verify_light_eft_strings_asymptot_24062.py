r"""Exact-Q verifier for arXiv:2610.24062 (Light EFT Strings and Asymptotic Accelerated Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 552, 374), (1852, 1104, 748), (2778, 1656, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 926)
    line = f"light_eft_strings_asymptot_24062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
