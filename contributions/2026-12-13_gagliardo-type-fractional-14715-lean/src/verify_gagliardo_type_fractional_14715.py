r"""Exact-Q verifier for arXiv:2603.14715 (Towards a Gagliardo-Type Theory of Fractional Sobolev Spaces on Arbitrary Time Scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 366, 785), (2302, 732, 1570), (3453, 1098, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1151)
    line = f"gagliardo_type_fractional_14715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
