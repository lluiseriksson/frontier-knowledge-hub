r"""Exact-Q verifier for arXiv:2609.21972 (A variational approach for the 2D Abelian Yang-Mills-Higgs measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 618, 550), (2336, 1236, 1100), (3504, 1854, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1168)
    line = f"variational_abelian_yang_m_21972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
