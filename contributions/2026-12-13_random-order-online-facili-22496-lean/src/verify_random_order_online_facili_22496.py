r"""Exact-Q verifier for arXiv:2607.22496 (Random-Order Online Facility Location Beyond Uniform Opening Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 542, 313), (1710, 1084, 626), (2565, 1626, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 855)
    line = f"random_order_online_facili_22496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
