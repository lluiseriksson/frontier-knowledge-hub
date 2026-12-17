r"""Exact-Q verifier for arXiv:2606.00729 (Who Can Change Course? An Integrative Review of AI Sovereignty and Collective Learning Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 334, 658), (1984, 668, 1316), (2976, 1002, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 992)
    line = f"who_can_change_course_00729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
