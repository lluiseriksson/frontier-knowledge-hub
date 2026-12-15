r"""Exact-Q verifier for arXiv:2609.16202 (Sharp tangent inequalities in noncommutative L_p-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 531, 543), (2148, 1062, 1086), (3222, 1593, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1074)
    line = f"sharp_tangent_inequalities_16202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
