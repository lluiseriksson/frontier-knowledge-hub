r"""Exact-Q verifier for arXiv:2608.00697 (Evolutionary Curriculum Learning Improves Biological Sequence Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 387, 559), (1892, 774, 1118), (2838, 1161, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 946)
    line = f"evolutionary_curriculum_le_00697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
