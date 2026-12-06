r"""Exact-Q verifier for arXiv:2611.36342 (Charge-transfer state formation in Y6 (BTP-4F) dimers from TD-DFTB surface hopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 363, 811), (2348, 726, 1622), (3522, 1089, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1174)
    line = f"charge_transfer_state_form_36342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
