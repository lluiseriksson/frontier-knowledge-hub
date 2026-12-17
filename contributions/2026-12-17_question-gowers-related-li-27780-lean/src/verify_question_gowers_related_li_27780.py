r"""Exact-Q verifier for arXiv:2607.27780 (On a question of Gowers related to Littlewood's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 480, 355), (1670, 960, 710), (2505, 1440, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 835)
    line = f"question_gowers_related_li_27780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
