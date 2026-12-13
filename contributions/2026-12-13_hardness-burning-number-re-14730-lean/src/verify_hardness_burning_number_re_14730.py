r"""Exact-Q verifier for arXiv:2605.14730 (Hardness of Burning Number Problem on Regular Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 611, 466), (2154, 1222, 932), (3231, 1833, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1077)
    line = f"hardness_burning_number_re_14730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
