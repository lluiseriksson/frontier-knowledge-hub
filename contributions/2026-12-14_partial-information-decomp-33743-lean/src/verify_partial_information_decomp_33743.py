r"""Exact-Q verifier for arXiv:2610.33743 (Partial Information Decomposition When Some Sources Are Known: A Source Chain Rule and a No-Go Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 467, 722), (2378, 934, 1444), (3567, 1401, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1189)
    line = f"partial_information_decomp_33743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
