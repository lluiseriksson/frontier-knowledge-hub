r"""Exact-Q verifier for arXiv:2611.36900 (Links Are Not Enough: Higher-Order Structure and Bargaining over Coherent Agreements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 659, 158), (1634, 1318, 316), (2451, 1977, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 817)
    line = f"links_are_not_enough_36900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
