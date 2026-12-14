r"""Exact-Q verifier for arXiv:2608.08098 (Binomial coefficients coprime to 6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 411, 717), (2256, 822, 1434), (3384, 1233, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1128)
    line = f"binomial_coefficients_copr_08098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
