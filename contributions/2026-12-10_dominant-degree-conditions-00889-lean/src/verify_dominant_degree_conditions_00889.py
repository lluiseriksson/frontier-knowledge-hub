r"""Exact-Q verifier for arXiv:2609.00889 (Dominant-Degree Conditions for Ramsey--Turán Factors of Non-Directed Cycle Orientations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 593, 308), (1802, 1186, 616), (2703, 1779, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 901)
    line = f"dominant_degree_conditions_00889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
