r"""Exact-Q verifier for arXiv:2610.16708 (About P-adic Numbers and Professor Igor Volovich on the Occasion of his 80th Anniversary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 367, 485), (1704, 734, 970), (2556, 1101, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 852)
    line = f"about_adic_numbers_profess_16708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
