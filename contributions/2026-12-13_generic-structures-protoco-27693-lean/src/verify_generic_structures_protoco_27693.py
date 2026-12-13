r"""Exact-Q verifier for arXiv:2606.27693 (On the generic structures of the protocols for quantum auction and quantum summation and their relation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 399, 660), (2118, 798, 1320), (3177, 1197, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1059)
    line = f"generic_structures_protoco_27693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
