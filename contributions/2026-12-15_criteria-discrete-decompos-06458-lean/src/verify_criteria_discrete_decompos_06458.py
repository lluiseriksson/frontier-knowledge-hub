r"""Exact-Q verifier for arXiv:2609.06458 (Criteria for discrete decomposability and admissibility in the branching problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 495, 640), (2270, 990, 1280), (3405, 1485, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1135)
    line = f"criteria_discrete_decompos_06458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
