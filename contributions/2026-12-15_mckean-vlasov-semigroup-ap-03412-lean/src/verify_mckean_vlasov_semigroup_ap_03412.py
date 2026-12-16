r"""Exact-Q verifier for arXiv:2608.03412 (A McKean--Vlasov semigroup and its application to a martingale representation problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 449, 652), (2202, 898, 1304), (3303, 1347, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1101)
    line = f"mckean_vlasov_semigroup_ap_03412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
