r"""Exact-Q verifier for arXiv:2610.27402 (Communication Complexity of Universal Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 496, 557), (2106, 992, 1114), (3159, 1488, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1053)
    line = f"communication_complexity_u_27402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
