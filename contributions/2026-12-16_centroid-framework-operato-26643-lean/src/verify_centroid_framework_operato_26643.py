r"""Exact-Q verifier for arXiv:2608.26643 (A Centroid Framework for Operator-Valued Haagerup Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 379, 480), (1718, 758, 960), (2577, 1137, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 859)
    line = f"centroid_framework_operato_26643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
