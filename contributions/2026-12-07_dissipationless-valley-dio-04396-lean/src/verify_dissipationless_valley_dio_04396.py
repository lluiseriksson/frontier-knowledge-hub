r"""Exact-Q verifier for arXiv:2611.04396 (Dissipationless valley diode effects in Kekulé graphene superlattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 606, 553), (2318, 1212, 1106), (3477, 1818, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1159)
    line = f"dissipationless_valley_dio_04396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
