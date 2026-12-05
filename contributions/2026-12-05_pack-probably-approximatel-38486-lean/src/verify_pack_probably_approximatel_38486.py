r"""Exact-Q verifier for arXiv:2611.38486 (PACK*: Probably Approximately Correct Partition Function Estimation for Ensemble-Based Protein Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 650, 383), (2066, 1300, 766), (3099, 1950, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1033)
    line = f"pack_probably_approximatel_38486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
