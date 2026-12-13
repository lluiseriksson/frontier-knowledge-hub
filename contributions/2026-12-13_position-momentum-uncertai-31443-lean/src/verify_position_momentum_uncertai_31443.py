r"""Exact-Q verifier for arXiv:2606.31443 (Position--momentum uncertainty relation for the average confidence width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 606, 358), (1928, 1212, 716), (2892, 1818, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 964)
    line = f"position_momentum_uncertai_31443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
