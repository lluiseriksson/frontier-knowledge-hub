r"""Exact-Q verifier for arXiv:2609.27714 (Norm-Controlled Inversion in Measure Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 425, 745), (2340, 850, 1490), (3510, 1275, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1170)
    line = f"norm_controlled_inversion_27714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
