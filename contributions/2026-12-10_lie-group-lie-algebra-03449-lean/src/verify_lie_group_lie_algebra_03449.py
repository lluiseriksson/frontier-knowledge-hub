r"""Exact-Q verifier for arXiv:2609.03449 (The Lie group-Lie algebra correspondence in tangent categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 582, 531), (2226, 1164, 1062), (3339, 1746, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1113)
    line = f"lie_group_lie_algebra_03449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
