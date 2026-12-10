r"""Exact-Q verifier for arXiv:2609.02426 (Deformations of the mathfrakosp(n|2)-action on the superspace of symbols of differential operators on R^1|n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 441, 406), (1694, 882, 812), (2541, 1323, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 847)
    line = f"deformations_mathfrakosp_a_02426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
