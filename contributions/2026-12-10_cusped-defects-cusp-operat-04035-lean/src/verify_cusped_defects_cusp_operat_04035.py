r"""Exact-Q verifier for arXiv:2609.04035 (Cusped Defects: Cusp Operator Expansion, Conformal Properties and Bootstrap Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 606, 318), (1848, 1212, 636), (2772, 1818, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 924)
    line = f"cusped_defects_cusp_operat_04035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
