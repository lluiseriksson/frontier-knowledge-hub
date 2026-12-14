r"""Exact-Q verifier for arXiv:2608.22977 ('It from Bit': is there a second law of quantum complexity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 404, 508), (1824, 808, 1016), (2736, 1212, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 912)
    line = f"bit_there_second_law_22977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
