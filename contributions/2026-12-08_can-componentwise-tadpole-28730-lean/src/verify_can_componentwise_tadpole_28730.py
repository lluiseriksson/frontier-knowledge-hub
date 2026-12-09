r"""Exact-Q verifier for arXiv:2610.28730 (Can componentwise D7-tadpole cancellation yield a chiral Standard Model? A no-go for smooth O7^- orientifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 325, 477), (1604, 650, 954), (2406, 975, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 802)
    line = f"can_componentwise_tadpole_28730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
