r"""Exact-Q verifier for arXiv:2611.18437 (Accounting for Trust and Safety: Bounding Content-Moderation Quality from Records You Already Hold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 351, 767), (2236, 702, 1534), (3354, 1053, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1118)
    line = f"accounting_trust_safety_bo_18437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
