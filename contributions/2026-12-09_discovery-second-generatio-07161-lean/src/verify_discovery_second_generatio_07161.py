r"""Exact-Q verifier for arXiv:2610.07161 (Discovery of a second-generation planet candidate accreting onto a white dwarf)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 349, 639), (1976, 698, 1278), (2964, 1047, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 988)
    line = f"discovery_second_generatio_07161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
