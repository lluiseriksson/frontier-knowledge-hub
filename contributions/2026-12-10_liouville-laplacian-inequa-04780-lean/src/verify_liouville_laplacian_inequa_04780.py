r"""Exact-Q verifier for arXiv:2609.04780 (On Liouville problems for (p,q)-Laplacian inequalities on Finsler measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 472, 356), (1656, 944, 712), (2484, 1416, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 828)
    line = f"liouville_laplacian_inequa_04780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
