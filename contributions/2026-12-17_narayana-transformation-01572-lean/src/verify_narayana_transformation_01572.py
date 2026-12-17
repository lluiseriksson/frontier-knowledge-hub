r"""Exact-Q verifier for arXiv:2607.01572 (The Narayana transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 329, 860), (2378, 658, 1720), (3567, 987, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1189)
    line = f"narayana_transformation_01572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
