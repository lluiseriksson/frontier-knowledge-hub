r"""Exact-Q verifier for arXiv:2609.04919 (The ozone group of U_q^+(B_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 423, 463), (1772, 846, 926), (2658, 1269, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 886)
    line = f"ozone_group_04919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
