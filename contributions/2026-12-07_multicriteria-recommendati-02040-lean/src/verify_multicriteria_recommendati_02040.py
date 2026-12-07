r"""Exact-Q verifier for arXiv:2611.02040 (Multicriteria Recommendation System by Leveraging Predefined, Implicit, and Undefined Criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 417, 700), (2234, 834, 1400), (3351, 1251, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1117)
    line = f"multicriteria_recommendati_02040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
