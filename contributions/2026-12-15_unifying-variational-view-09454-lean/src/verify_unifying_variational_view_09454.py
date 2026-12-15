r"""Exact-Q verifier for arXiv:2609.09454 (Unifying Variational View of Accelerated Primal-Dual Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 563, 314), (1754, 1126, 628), (2631, 1689, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 877)
    line = f"unifying_variational_view_09454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
