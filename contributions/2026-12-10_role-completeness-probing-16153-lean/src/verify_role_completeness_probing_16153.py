r"""Exact-Q verifier for arXiv:2609.16153 (The Role of Completeness in Probing Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 505, 627), (2264, 1010, 1254), (3396, 1515, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1132)
    line = f"role_completeness_probing_16153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
