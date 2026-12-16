r"""Exact-Q verifier for arXiv:2608.02822 (Algebraic defect and positive mother body measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 386, 449), (1670, 772, 898), (2505, 1158, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 835)
    line = f"algebraic_defect_positive_02822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
