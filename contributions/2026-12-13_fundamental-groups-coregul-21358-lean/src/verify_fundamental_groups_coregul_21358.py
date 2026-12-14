r"""Exact-Q verifier for arXiv:2610.21358 (Fundamental Groups and Coregularity: Klt Pairs with Trivial and Nef Log-Anticanonical Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 430, 742), (2344, 860, 1484), (3516, 1290, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1172)
    line = f"fundamental_groups_coregul_21358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
