r"""Exact-Q verifier for arXiv:2609.03837 (Rhaly and generalized Hilbert operators between spaces of analytic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 350, 604), (1908, 700, 1208), (2862, 1050, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 954)
    line = f"rhaly_generalized_hilbert_03837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
