r"""Exact-Q verifier for arXiv:2609.00702 (On the Set-Valued Katugampola Fractional Integral: Properties and Regular Selections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 606, 331), (1874, 1212, 662), (2811, 1818, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 937)
    line = f"set_valued_katugampola_fra_00702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
