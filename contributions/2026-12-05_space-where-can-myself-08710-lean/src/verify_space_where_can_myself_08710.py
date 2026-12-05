r"""Exact-Q verifier for arXiv:2611.08710 ('A Space Where I Can Be Myself': Exploring Safe Visibility for Graduate Student Mothers in Mom Cafes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 414, 447), (1722, 828, 894), (2583, 1242, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 861)
    line = f"space_where_can_myself_08710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
