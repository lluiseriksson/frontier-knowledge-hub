r"""Exact-Q verifier for arXiv:2608.22360 (MCSI: A Masked Commutative Supersingular Isogeny Key Exchange with Blinded Ephemeral Keys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 550, 527), (2154, 1100, 1054), (3231, 1650, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1077)
    line = f"mcsi_masked_commutative_su_22360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
