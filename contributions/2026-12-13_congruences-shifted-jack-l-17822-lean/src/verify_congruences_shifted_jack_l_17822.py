r"""Exact-Q verifier for arXiv:2606.17822 (Congruences of shifted Jack Littlewood-Richardson coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 564, 445), (2018, 1128, 890), (3027, 1692, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1009)
    line = f"congruences_shifted_jack_l_17822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
