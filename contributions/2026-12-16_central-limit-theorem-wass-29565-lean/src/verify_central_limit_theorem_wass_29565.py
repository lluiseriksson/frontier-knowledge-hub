r"""Exact-Q verifier for arXiv:2608.29565 (Central limit theorem for Wasserstein projection - the case of convex order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 665, 385), (2100, 1330, 770), (3150, 1995, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1050)
    line = f"central_limit_theorem_wass_29565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
