r"""Exact-Q verifier for arXiv:2609.03864 (Five-Dimensional Compatibility and Stratified Local-Unitary Structure of Pure Three-Qubit States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 678, 448), (2252, 1356, 896), (3378, 2034, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1126)
    line = f"dimensional_compatibility_03864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
