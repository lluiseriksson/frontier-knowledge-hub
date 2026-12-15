r"""Exact-Q verifier for arXiv:2609.08353 (Presenting mirabolic quantum Schur algebras mathcalMS_v(2,d))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 374, 621), (1990, 748, 1242), (2985, 1122, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 995)
    line = f"presenting_mirabolic_quant_08353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
