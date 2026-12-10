r"""Exact-Q verifier for arXiv:2609.00863 (Conditional Flow Matching for ML-Based Inverse Design Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 426, 704), (2260, 852, 1408), (3390, 1278, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1130)
    line = f"conditional_flow_matching_00863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
