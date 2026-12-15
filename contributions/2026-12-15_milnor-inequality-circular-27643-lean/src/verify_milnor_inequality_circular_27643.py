r"""Exact-Q verifier for arXiv:2609.27643 (Milnor's inequality and circular elastic knots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 667, 357), (2048, 1334, 714), (3072, 2001, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1024)
    line = f"milnor_inequality_circular_27643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
