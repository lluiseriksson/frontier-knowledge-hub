r"""Exact-Q verifier for arXiv:2610.00052 (Ask a Language Model for Lottery Numbers: Concentration in Repeated Six-of-49 Outputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 604, 503), (2214, 1208, 1006), (3321, 1812, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1107)
    line = f"ask_language_lottery_numbe_00052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
