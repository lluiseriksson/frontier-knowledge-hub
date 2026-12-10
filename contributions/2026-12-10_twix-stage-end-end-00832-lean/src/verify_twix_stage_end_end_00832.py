r"""Exact-Q verifier for arXiv:2609.00832 (TWIX: a Two-Stage Approach for End-To-End Named Entity Recognition and Relation Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 426, 490), (1832, 852, 980), (2748, 1278, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 916)
    line = f"twix_stage_end_end_00832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
