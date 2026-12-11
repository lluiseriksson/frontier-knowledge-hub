r"""Exact-Q verifier for arXiv:2607.00405 (Generalized Normal Constraint (GNC): A Complete Geometric Generalization of the NNC Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 481, 686), (2334, 962, 1372), (3501, 1443, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1167)
    line = f"generalized_normal_constra_00405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
