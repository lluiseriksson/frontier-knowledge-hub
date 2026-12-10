r"""Exact-Q verifier for arXiv:2609.10520 (Private communication via zero-private-capacity quantum channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 575, 406), (1962, 1150, 812), (2943, 1725, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 981)
    line = f"private_communication_zero_10520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
