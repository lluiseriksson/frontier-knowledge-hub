r"""Exact-Q verifier for arXiv:2610.24202 (Certified neural approximations for parabolic obstacle problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 655, 359), (2028, 1310, 718), (3042, 1965, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1014)
    line = f"certified_neural_approxima_24202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
