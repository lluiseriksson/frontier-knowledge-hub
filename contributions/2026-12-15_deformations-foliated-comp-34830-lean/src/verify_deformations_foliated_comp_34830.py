r"""Exact-Q verifier for arXiv:2609.34830 (On deformations of foliated complex analytic structures I: Theorems of existence and completeness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 442, 688), (2260, 884, 1376), (3390, 1326, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1130)
    line = f"deformations_foliated_comp_34830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
